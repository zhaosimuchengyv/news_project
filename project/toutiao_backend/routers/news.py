from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.DataBase_config import get_db
from crud import news

# 创建一个路由
router = APIRouter(prefix="/api/news", tags=["news"])#prefix: 接口前缀，tags: 接口标签

@router.get("/categories")
async def get_categories(db: AsyncSession = Depends(get_db),skip: int=0, limit: int=100):
    news_category_list = await news.get_news_categories(db,skip,limit)
    return {
        "code": 200,
        "message": "success",
        "data": news_category_list
    }

@router.get("/list")
async def get_news_list(
        category_id: int = Query(...,alias="categoryId" ),
        db: AsyncSession = Depends(get_db),
        page: int = 1,
        pageSize: int = Query(10, ge=1, le=100, alias="pageSize")):
    """
      获取新闻列表
      :param db:
      :param categoryId: 分类ID,必填
      :param skip:
      :param limit:
      :return:
      """
    offset = (page-1)*pageSize
    new_list = await news.get_news_by_category(category_id,db,offset,pageSize)
    total = await news.get_news_count_by_category(category_id,db)
    #是否有更多
    has_more = True if (offset + len(new_list)) < total else False
    return {
        "code": 200,
        "message": "success",
        "data": {
            "list": new_list,
            "total": total,
            "hasMore": has_more
        }
    }

@router.get("/detail")
async def get_news_detail(id: int,db: AsyncSession = Depends(get_db)):
    """
      获取新闻详情
      :param id: 新闻ID
      :param db:
      :return:
      """
    #判断新闻是否存在
    news_detail = await news.get_news_detail(id,db)
    if not news_detail:
        raise HTTPException(status_code=404, detail="新闻不存在")
    related_news = await news.get_related_news(id,db,news_detail.category_id)
    views_res = await news.update_news_views(id,db)
    if not views_res:
        raise HTTPException(status_code=500, detail="更新新闻浏览量失败")
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "publishTime": news_detail.publish_time,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "relatedNews": related_news
        }
    }
