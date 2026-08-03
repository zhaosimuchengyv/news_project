from datetime import datetime, UTC

from sqlalchemy import Integer, UniqueConstraint, Index, DateTime, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped

from models import Base


class Favorite(Base):
    __tablename__ = "favorite"
    #创建索引: 提升查询效率
    __table_args__ = (
        UniqueConstraint('user_id', 'news_id'),
        Index('fk_favorite_user_id_fk', 'user_id'),
        Index('fk_favorite_news_id_fk', 'news_id'),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # 外键关联 users.id
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    # 外键关联 news.id
    news_id: Mapped[int] = mapped_column(ForeignKey("news.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        nullable=False
    )

    def __repr__(self):
        return f"<Favorite(id={self.id}, user_id={self.user_id}, news_id={self.news_id}, created_at={self.created_at})>"