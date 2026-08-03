from pydantic import BaseModel, Field


class AddHistoryRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")