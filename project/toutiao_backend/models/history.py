from datetime import datetime

from sqlalchemy import Integer, DateTime, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column

from models import Base


class History(Base):
    __tablename__ = "history"
    __table_args__ = (
        UniqueConstraint('user_id', 'news_id'),
        Index('fk_history_user_id_fk', 'user_id'),
        Index('fk_history_news_id_fk', 'news_id'),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    news_id: Mapped[int] = mapped_column(Integer, nullable=False)
    view_time: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now)