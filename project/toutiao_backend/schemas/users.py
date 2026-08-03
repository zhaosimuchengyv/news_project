from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class UserRequest(BaseModel):
    """
    用户模型
    """
    username: str
    password: str


class UserInfoBase(BaseModel):
    """
    用户信息基础模型
    """
    nickname: Optional[str] = Field(None,max_length=50,description="昵称")
    avatar: Optional[str] = Field(None,max_length=255,description="头像URL")
    gender: Optional[str] = Field(None,max_length=10,description="性别")
    bio: Optional[str] = Field(None,max_length=500,description="简介")

class UserInfo(UserInfoBase):
    """
    用户信息模型
    """
    id: int
    username: str
    #模型类配置
    model_config = ConfigDict(from_attributes=True)

class UserAuthResponse(BaseModel):
   token: str
   user_info: UserInfo = Field(...,alias="userInfo")
   #模型类配置
   model_config = ConfigDict(
       populate_by_name=True,
       from_attributes=True
   )


#更新用户信息模型
class UpdateUserInfo(UserInfoBase):
    """
    更新用户信息模型
    """
    phone: Optional[str] = Field(None,min_length=11,max_length=11,description="手机号")

#修改密码模型
class UpdatePassword(BaseModel):
    """
    修改密码模型
    """
    old_password: str = Field(...,min_length=6,max_length=20,description="旧密码",alias="oldPassword")
    new_password: str = Field(...,min_length=6,max_length=20,description="新密码",alias="newPassword")
