# ---- ORM 模型（数据库表 ai_chat） ----
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field
from sqlalchemy import Integer, DateTime, JSON, Text, Index, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from models import Base


class AiChat(Base):
    """AI 对话记录表 ORM 模型"""
    __tablename__ = "ai_chat"
    # 创建索引: 按用户查询对话记录
    __table_args__ = (
        Index('fk_ai_chat_user_idx', 'user_id'),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="记录ID")
    # 外键关联 users.id
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False, comment="用户ID")
    # 对话消息列表，以 JSON 字符串存储 [{role, content}, ...]
    message: Mapped[str] = mapped_column(Text, nullable=False, comment="对话消息列表(JSON字符串)")
    response: Mapped[str] = mapped_column(Text, nullable=False, comment="AI 回复内容")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="创建时间")

    def __repr__(self):
        return f"<AiChat(id={self.id}, user_id={self.user_id}, created_at={self.created_at})>"


# ---- 请求体模型 ----
class ChatMessage(BaseModel):
    """单条聊天消息"""
    role: str = Field(..., description="消息角色: user / assistant / system")
    content: str = Field(..., description="消息内容")


class ChatRequest(BaseModel):
    """聊天请求体"""
    messages: List[ChatMessage] = Field(..., description="对话消息列表")
    model: Optional[str] = Field(None, description="模型名称，不传则使用配置默认值")
    temperature: Optional[float] = Field(None, description="温度参数")
    max_tokens: Optional[int] = Field(None, description="最大token数")
