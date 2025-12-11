from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import JSON, Column

class Sale(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    data1: str
    data2: str
    percent: int
    chip: Optional[List[int]] = Field(
        default_factory=list,
        sa_column=Column(JSON)  
    )

    class Config:
        json_schema_extra  = {
            "example": {
            "data1": "01/02/2024",
            "data2": "01/04/2024",
            "percent": 30,
            "chip": [],
        }
        }