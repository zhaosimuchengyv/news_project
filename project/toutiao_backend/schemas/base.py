from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class NewsItemBase(BaseModel):
    """新闻信息"""
    id : int = Field(...)
    title : str
    description : Optional[str] = None
    image: Optional[str] = None
    author: Optional[str] = None
    views: int
    category_id: int = Field(alias="categoryId")
    publish_time: Optional[datetime] = Field(None, alias="publishedTime")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )