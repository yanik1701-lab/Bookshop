
from typing import List, Optional
from sqlmodel import SQLModel, Field
from typing import List, Optional
from sqlalchemy import JSON, Column

class Review(SQLModel, table=True):
     id: Optional[int] = Field(default=None, primary_key=True)
     id_user: int
     id_book: int
     text: str
     class Config:
        json_schema_extra = {
            "example": {
            "id_user": 1,
            "id_book": 2,
            "text": "Шедевр"
        }
        }

class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    author: str
    description: str
    cover: str
    size: str
    picture: str
    genre: str
    raiting: str
    price: int
    reviews: Optional[List[Review]] = Field(
        default=None,
        sa_column=Column(JSON) 
    )

    class Config:
        json_schema_extra = {
            "example": {
            "title": "Жизнь взаймы",
            "author": "Эрих Мария Ремарк",
            "description": "Эту жизнь герои отвоевывают у смерти!  Когда терять уже нечего...",
            "cover": "Твердая",
            "size": "Карманная",
            "picture": "Ссылка",
            "genre": "Драма",
            "raiting": "16+",
            "price": 800
        }
        }

class Order(SQLModel, table=True):
    __tablename__ = "orders"
    id: Optional[int] = Field(default=None, primary_key=True)
    data: str
    total: int
    books: List[Book] = Field(
        default=[],
        sa_column=Column(JSON)  # Храним как JSON
    )
    status: str

    class Config:
            json_schema_extra = {
                "example": {
                "data": "30/10/2025",
                "total": 9000,
                "books": [],
                "status": "Доставлен"
            }
            }