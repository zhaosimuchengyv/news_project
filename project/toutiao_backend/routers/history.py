
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.DataBase_config import get_db
from crud.history import crud_add_history, crud_get_history_list, crud_delete_history, crud_clear_history
from models.users import User
from schemas.history import AddHistoryRequest
from utils.auth import get_current_user
from utils.response import success_response

router = APIRouter(prefix="/api/history", tags=["history"])

@router.post("/add")
async def add_history(data: AddHistoryRequest, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """
    添加历史记录
    """
    result = await crud_add_history(data.news_id, user.id, db)
    return success_response(message="添加成功", data=result)

@router.get("/list")
async def get_history_list(page: int = Query(1, ge=1),page_size: int = Query(10, ge=1, le=100, alias="pageSize"), user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """
    获取历史记录列表
    """
    rows, total = await crud_get_history_list(user.id, db, page, page_size)
    history_list = [
        {
            **{k: v for k, v in news.__dict__.items() if k != '_sa_instance_state'},
            "history_id": history_id
        }
        for news, history_id in rows
    ]
    has_more = total > page * page_size
    return success_response(message="获取成功", data= {"list": history_list, "total": total, "hasMore": has_more})

#删除单条记录
@router.delete("/delete/{history_id}")
async def delete_history(history_id: int, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """
    删除单条历史记录
    """
    result = await crud_delete_history(history_id, user.id, db)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="删除失败")
    return success_response(message="删除成功")

@router.delete("/clear")
async def clear_history(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """
    清空历史记录
    """
    await crud_clear_history(user.id, db)
    return success_response(message=f"清空成功")