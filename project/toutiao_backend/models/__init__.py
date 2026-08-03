from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """所有 ORM 模型共享的基类。"""
    pass


# 导入所有模型子模块，确保所有表都注册到 Base.metadata，
# 这样字符串形式的外键（如 ForeignKey("user.id")）无论导入顺序如何都能正确解析
from models import ai_chat, favorite, history, news, users  # noqa: E402,F401

