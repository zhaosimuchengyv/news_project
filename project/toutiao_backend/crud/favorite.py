from sqlalchemy import select, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News


#检查收藏状态：验证用户是否登录(token)->验证用户是否收藏了该新闻(news_id)
async def crud_check_favorite(news_id: int, user_id: int, db: AsyncSession):
    result = await db.execute(select(Favorite).where(Favorite.news_id == news_id, Favorite.user_id == user_id))
    return result.scalar_one_or_none() is not None

#添加收藏
async def crud_add_favorite(news_id: int, user_id: int, db: AsyncSession):
    favorite = Favorite(news_id=news_id, user_id=user_id)
    db.add(favorite)
    # 先flush，获取自增ID，事务不关闭
    await db.flush()
    # 刷新对象填充数据库自动生成字段（id、create_at等）
    await db.refresh(favorite)
    return favorite

#取消收藏
async def crud_remove_favorite(news_id: int, user_id: int, db: AsyncSession):
    stmt = delete(Favorite).where(Favorite.news_id == news_id, Favorite.user_id == user_id)
    result = await db.execute(stmt)
    return result.rowcount > 0

#获取收藏列表+分页功能
async def crud_get_favorite_list( db: AsyncSession,user_id: int, page: int = 1, page_size: int = 10):
    #总量+收藏列表
    count_query = select(func.count()).where(Favorite.user_id == user_id)
    count_result = await db.execute(count_query)
    total = count_result.scalar_one()
    #获取收藏列表
    # select(查询主体).join(联合查询,联合查询的条件).where().order_by().offset().limit()
    query = (select(News, Favorite.created_at.label("favorite_created_at"), Favorite.id.label("favorite_id"))
             .join(Favorite, Favorite.news_id == News.id)
             .where(Favorite.user_id == user_id)
             .order_by(Favorite.created_at.desc())
             .offset((page - 1) * page_size)
             .limit(page_size)
             )
    result = await db.execute(query)
    rows = result.all()
    return rows, total

#清空收藏列表,返回多少条数据
async def crud_clear_favorite_list(user_id: int, db: AsyncSession):
    stmt = delete(Favorite).where(Favorite.user_id == user_id)
    result = await db.execute(stmt)
    return result.rowcount or 0



