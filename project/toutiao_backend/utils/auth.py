#整合 根据token查询用户信息
from fastapi import Header, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.DataBase_config import get_db
from crud.users import get_user_by_token


async def get_current_user(
        authorization: str = Header(...,alias="Authorization"),
        db: AsyncSession = Depends(get_db)
):
    token = authorization.replace("Bearer ","")
    user = await get_user_by_token(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="令牌无效")
    return user
