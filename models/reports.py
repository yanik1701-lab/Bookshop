from sqlmodel import SQLModel, Field
from typing import Optional


class Report(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    type: str
    rep: str
    total: int

    class Config:
        json_schema_extra  = {
            "example": {
                "data": "11/02/2024",
                "type": "Ежемесячный",
                "rep": "Ссылка",
                "total": 10000
        }
        }
