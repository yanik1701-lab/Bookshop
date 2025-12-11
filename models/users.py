from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import JSON, Column
from models.orders import Order

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    password: str
    username: str
    orders: Optional[List[Order]] = Field(
        default=None,
        sa_column=Column(JSON) 
    )

    class Config:
        json_schema_extra  = {
            "example": {
            "email": "fastapi@packt.com",
            "password": "blue is the best colour",
            "username": "strong!!!",
            "orders": [],
            }
        }

class UserSignIn(SQLModel):
    email: str
    password: str
    class Config:
        json_schema_extra  = {
            "example": {
                "email": "fastapi@packt.com",  
                "password": "strong!!!"  
            }
        }