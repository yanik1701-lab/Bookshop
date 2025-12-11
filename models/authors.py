from sqlmodel import SQLModel, Field
from typing import Optional, List
from models.orders import Book
from sqlalchemy import JSON, Column

class Author(SQLModel, table = True):
    id: Optional[int] = Field(default=None, primary_key=True)
    phone: str
    name: str
    books: Optional[List[Book]] = Field(
        default=None,
        sa_column=Column(JSON) 
    )
    class Config:
            json_schema_extra = {
                "example": {
                "phone": "89171111111",
                "name": "Стивен Кинг",
                "books": []
            }
            }

class AuthorApplication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    author_name: str
    author_email: str
    author_phone: str
    book_title: str
    annotation: str
    genres: List[str] = Field(
        default=[],
        sa_column=Column(JSON) 
    )
    file: str 
    status: str
    date: str 
    
    class Config:
        json_schema_extra  = {
            "example": {
                "author_name": "Имя Фамилия",
                "author_email": "ivan.petrov@.com",
                "author_phone": "+79161234567",
                "book_title": "Далекие часы",
                "annotation": "Загадочная аннотация...",
                "genres": ["Детектив", "Триллер", "Мистика"],
                "file": "Ссылка",
                "status": "На рассмотрении",
                "submitted_date": "15.03.2024"
            }
        }
