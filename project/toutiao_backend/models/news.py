from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, String, Float, DateTime, Text, Index
from sqlalchemy.orm import Mapped, mapped_column

from models import Base


class NewsBaseModel(Base):
    __abstract__ = True  # 这个类不会创建表，只作为基类
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(),  # 默认值
        comment="创建时间"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        comment="更新时间"
    )


class NewsCategory(NewsBaseModel):
    __tablename__ = "news_category"  # 表名必须与数据库中的一致

    # 字段名、类型、约束必须与现有表完全匹配
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable= False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    def __repr__(self):
        return f"<NewsCategory(id={self.id}, name={self.name}, sort_order={self.sort_order})>"

class News(NewsBaseModel):
    __tablename__ = "news"
    #创建索引: 提升查询效率
    __table_args__ = (
        Index('fk_news_category_id_fk', 'category_id'),#高频查询索引
        Index('idx_publish_time', 'publish_time')#按发布时间排序
    )
    #Mapped[str] → 数据库字段 不允许为空;Mapped[Optional[str]] → 允许为空
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="新闻ID")
    title: Mapped[str] = mapped_column(String(100), nullable=False, comment="新闻标题")
    description: Mapped[Optional[str]] = mapped_column(String(500), comment="新闻描述")
    content: Mapped[str] = mapped_column(Text, nullable=False, comment="新闻内容")
    image: Mapped[Optional[str]] = mapped_column(String(255), nullable=False, comment="新闻图片")
    author: Mapped[Optional[str]] = mapped_column(String(50), nullable=False, comment="新闻作者")
    category_id: Mapped[int] = mapped_column(Integer, nullable=False, comment="新闻分类ID")
    views: Mapped[int] = mapped_column(Integer, default=0, comment="新闻浏览量")
    publish_time: Mapped[datetime] = mapped_column(DateTime, nullable=False, comment="新闻发布时间")

