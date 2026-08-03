from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.DataBase_config import get_db
from crud.users import get_user_by_username, create_user, generate_token, authenticate_user, \
    update_user_info as crud_update_user_info, crud_update_user_password
from models.users import User
from schemas.users import UserRequest, UserAuthResponse, UserInfo, UpdateUserInfo, UpdatePassword
from utils.auth import get_current_user
from utils.response import success_response

#创建user路由
router = APIRouter(prefix="/api/user", tags=["users"])

@router.post("/register")
async def register(user_data: UserRequest,db: AsyncSession = Depends(get_db)):  #用户信息、db
    if await get_user_by_username(user_data.username,db):
        raise HTTPException(status_code=400, detail="用户已存在")
    user = await create_user(user_data,db)
    token = await generate_token(user.id,db)
    await db.commit()
    # return {
    #     "code": 200,
    #     "message": "注册成功",
    #     "data": {
    #         "token": token,
    #         "userInfo": {
    #             "id": user.id,
    #             "username": user.username,
    #             "bio": user.bio,
    #             "avatar": user.avatar
    #         }
    #     }
    # }
    response_data = UserAuthResponse(token = token, userInfo=UserInfo.model_validate(user))
    return success_response(message="注册成功",data=response_data)


@router.post("/login")
async def login(user_data: UserRequest,db: AsyncSession = Depends(get_db)):
    user = await authenticate_user(user_data.username, user_data.password,db)
    if not user:
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    token = await generate_token(user.id,db)
    await db.commit()
    response_data = UserAuthResponse(token = token, userInfo=UserInfo.model_validate(user))
    return success_response(message="登录成功",data=response_data)

@router.get("/info")
async def get_user_info(user: User = Depends(get_current_user)):
    return success_response(message="获取用户信息成功",data=UserInfo.model_validate(user))

#修改用户信息:验证Token>更新(用户输入数据 put 提交>语求体参数>定义Pydantic模型类)->响应结果
@router.put("/update")
async def update_user_info(user_data: UpdateUserInfo,user: User = Depends(get_current_user),db: AsyncSession = Depends(get_db)):
    user = await crud_update_user_info(user_data,user.username,db)
    return success_response(message="更新用户信息成功",data=UserInfo.model_validate(user))

#修改密码:验证Token>更新(用户输入数据 put 提交>语求体参数>定义Pydantic模型类)->响应结果
@router.put("/password")
async def update_user_password(user_data: UpdatePassword,user: User = Depends(get_current_user),db: AsyncSession = Depends(get_db)):
    result = await crud_update_user_password(user_data,user,db)
    if not result:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="修改密码失败")
    return success_response(message="修改密码成功",data=None)



