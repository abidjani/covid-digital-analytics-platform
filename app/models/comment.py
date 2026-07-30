from pydantic import BaseModel, Field
from datetime import datetime


class CommentCreate(BaseModel):
    chart: str = Field(..., min_length=1, max_length=100)
    country: str
    year: int
    month: int
    author: str = Field(..., min_length=2, max_length=50)
    comment: str = Field(..., min_length=1, max_length=500)


class CommentResponse(CommentCreate):
    id: str
    created_at: datetime