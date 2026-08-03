#数据库增删改查
from fastapi.encoders import jsonable_encoder
from sqlalchemy import select, func, update
from sqlalchemy.ext.asyncio import AsyncSession

from cache.news_cache import get_categories_cache, set_categories_cache, get_news_list_cache, set_news_list_cache
from models.news import NewsCategory,News

#查询所有分类
async def get_news_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    # 先尝试从缓存中获取
    cached_categories = await get_categories_cache()
    if cached_categories:
        return cached_categories

    result = await db.execute(select(NewsCategory).offset(skip).limit(limit))
    categories = result.scalars().all()  # ORM对象
    cc = jsonable_encoder(categories)     # 统一序列化成纯字典
    if categories:
        await set_categories_cache(cc)
    return cc                             # 未命中也返回纯字典



#查询指定分类下的新闻
async def get_news_by_category(category_id,db: AsyncSession,offset,pageSize):
    #先尝试从缓存中获取
    #offset = (page-1)*pageSize
    page = offset // pageSize +1
    cached_new_list = await get_news_list_cache(category_id,page,pageSize)
    if cached_new_list:
        return cached_new_list
    result = await db.execute(select(News).where(News.category_id == category_id).offset(offset).limit(pageSize))
    new_list = result.scalars().all()
    #写入缓存
    nc = jsonable_encoder(new_list)
    if new_list:
        await set_news_list_cache(category_id,page,pageSize,nc)
    return nc


#查询指定分类下的新闻数量
async def get_news_count_by_category(category_id,db: AsyncSession):
    result = await db.execute(select(func.count(News.id)).where(News.category_id == category_id))
    return result.scalar_one()#只能有一个结果，否则会报错


#查询新闻详情
async def get_news_detail(id,db: AsyncSession):
    result = await db.execute(select(News).where(News.id == id))
    return result.scalar_one_or_none()


#更新新闻浏览量
async def update_news_views(id,db: AsyncSession):
    result = await db.execute(update(News).where(News.id == id)
                              .values(views=News.views+1))
    await db.commit()
    #检查数据库是否有该条数据（是否命中了数据）
    return result.rowcount > 0


#获取同类其他新闻
async def get_related_news(id,db: AsyncSession,category_id,limit: int=5):
    result = await db.execute(select(News).where(News.category_id == category_id, News.id != id)
                              .order_by(News.publish_time.desc(), News.views.desc())  # 排序,默认为升序，desc是降序
                              .limit(limit))
    # return result.scalars().all()
    relate_news = result.scalars().all()
    #列表推导式 推导出新闻的核心数据，然后返回
    return[{
        "id": id,
        "title": news_detail.title,
        "content": news_detail.content,
        "image": news_detail.image,
        "author": news_detail.author,
        "publishTime": news_detail.publish_time,
        "categoryId": news_detail.category_id,
        "views": news_detail.views,
    } for news_detail in relate_news]
