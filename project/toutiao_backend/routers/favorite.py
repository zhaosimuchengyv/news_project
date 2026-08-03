from fastapi import APIRouter, Query, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.DataBase_config import get_db
from models.users import User
from schemas.favorite import FavoriteCreateRequest, FavoriteListResponse
from utils.auth import get_current_user
from utils.response import success_response
from crud.favorite import crud_check_favorite, crud_add_favorite, crud_remove_favorite, crud_get_favorite_list, \
    crud_clear_favorite_list

router = APIRouter(prefix="/api/favorite", tags=["favorite"])

#检查新闻收藏状态
@router.get("/check")
async def check_favorite(news_id: int = Query(..., alias="newsId"),user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    favorite = await crud_check_favorite(news_id,user.id,db)
    # return {
    #     "code": 200,
    #     "message": "success",
    #     "data": {"isFavorite": favorite}
    # }
    return success_response(message="success",data={"isFavorite": favorite})

@router.post("/add")
async def add_favorite(data: FavoriteCreateRequest,user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    favorite = await crud_add_favorite(data.news_id,user.id,db)
    # return {
    #     "code": 200,
    #     "message": "success",
    #     "data": {}
    # }
    return success_response(message="收藏成功",data=favorite)

@router.delete("/remove")
async def remove_favorite(news_id: int = Query(..., alias="newsId"),user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await crud_remove_favorite(news_id,user.id,db)
    if not result:
        return HTTPException(status_code=status.HTTP_404_BAD_REQUEST, detail="取消收藏失败")
    return success_response(message="取消收藏成功")

@router.get("/list")
async def get_favorite_list(page: int = Query(1, ge=1),page_size: int = Query(10, ge=1, le=100, alias="pageSize"),user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    rows, total = await crud_get_favorite_list(db,user.id,page,page_size)
    favorite_list = [ {
        **{k: v for k, v in news.__dict__.items() if k != '_sa_instance_state'},
        "favorite_created_at": favorite_created_at,
        "favorite_id": favorite_id
    }for news, favorite_created_at, favorite_id in rows]
    has_more = total > page * page_size
    data = FavoriteListResponse(list=favorite_list, total=total, hasMore=has_more)
    # return success_response(message="success",data= {"list": favorite_list, "total": total, "hasMore": has_more})
    return success_response(message="success",data=data)

@router.delete("/clear")
async def clear_favorite(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    total = await crud_clear_favorite_list(user.id,db)
    return success_response(message=f"成功删除{total}条收藏记录")