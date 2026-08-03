from sqlalchemy import select, func, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.operators import add

from models.history import History
from models.news import News


#添加历史浏览记录
async def crud_add_history(news_id: int, user_id: int, db: AsyncSession):
    history = History(news_id=news_id, user_id=user_id)
    db.add(history)
    await db.flush()
    await db.refresh(history)
    return history

#获取历史浏览记录+分页功能
async def crud_get_history_list(user_id: int, db: AsyncSession,page: int = 1, page_size: int = 10):
    query = (select(News, History.id.label("history_id"))
             .join(History, History.news_id == News.id)
             .where(History.user_id == user_id)
              .order_by(History.view_time.desc())
              .offset((page - 1) * page_size)
              .limit(page_size)
             )
    result = await db.execute(query)
    rows = result.all()
    count = await db.execute(select(func.count()).where(History.user_id == user_id))
    total = count.scalar_one()
    return rows, total

#删除单条记录
async def crud_delete_history(history_id: int,user_id: int, db: AsyncSession):
    stmt = delete(History).where(History.id == history_id, History.user_id == user_id)
    result = await db.execute(stmt)
    return result.rowcount > 0

#清空历史记录
async def crud_clear_history(user_id: int, db: AsyncSession):
    stmt = delete(History).where(History.user_id == user_id)
    result = await db.execute(stmt)
    return result.rowcount or 0
