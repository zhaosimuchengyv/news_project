import uuid
from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from models.users import User, UserToken
from schemas.users import UserRequest, UpdateUserInfo, UpdatePassword
from utils.security import hash_password, verify_password


#根据用户名查询数据库
async def get_user_by_username(username: str, db: AsyncSession):
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()

#创建用户
async def create_user(user_data: UserRequest, db: AsyncSession):
    #先加密密码
    hash_get_password = hash_password(user_data.password)
    new_user = User(
        username=user_data.username,
        password=hash_get_password
    )
    db.add(new_user)
    # 先flush，获取自增ID，事务不关闭
    await db.flush()
    # 刷新对象填充数据库自动生成字段（id、create_at等）
    await db.refresh(new_user)
    return new_user

#生成token
async def generate_token(user_id: int, db: AsyncSession):
    # 生成token + 过期时间 -> 查询数据块 -》有：更新，无：插入
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=7)
    result = await db.execute(
        select(UserToken).where(UserToken.user_id == user_id)
    )
    user_token = result.scalar_one_or_none()
    if user_token:
        user_token.token = token
        user_token.expires_at = expires_at
    else:
        new_user_token = UserToken(
            user_id=user_id,
            token=token,
            expires_at=expires_at
        )
        db.add(new_user_token)
    return token

async def authenticate_user(username: str, password: str, db: AsyncSession):
    user = await get_user_by_username(username, db)
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

async def get_user_by_token(token: str, db: AsyncSession):
    user_token = await db.execute(
        select(UserToken).where(UserToken.token == token)
    )
    result = user_token.scalar_one_or_none()
    if not result or result.expires_at < datetime.now():
        return None
    user = await db.execute(select(User).where(User.id == result.user_id))
    return user.scalar_one_or_none()


#更新用户信息方法: update更新->检查是否有值->查询回显
async def update_user_info(user_data: UpdateUserInfo,username: str, db: AsyncSession):
    # user_data 是一个Pydantic类型，得到字典 >**解包
    # 没有设置值的不更新
    query = update(User).where(User.username == username).values(**user_data.model_dump(exclude_unset=True,exclude_none=True))
    result = await db.execute(query)
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="用户不存在")
    # 查询用户信息
    user = await get_user_by_username(username, db)
    return user

#修改密码方法:
async def crud_update_user_password(user_data: UpdatePassword,user: User, db: AsyncSession):
    #验证旧密码
    if not verify_password(user_data.old_password, user.password):
        return  False
    user.password = hash_password(user_data.new_password)
    # 更新:由SQLAlchemy真正接管这个User 对象，确保可以commit
    db.add(user)
    await db.flush()
    await db.refresh(user)
    return True


