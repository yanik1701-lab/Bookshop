from fastapi import FastAPI, Query, HTTPException, APIRouter, status, Depends
from sqlmodel import Session, select
from typing import List
from models.orders import Book, Order, Review
from database.connection import get_session

book_router = APIRouter(prefix="/books", tags=["Books"])
order_router = APIRouter(prefix="/orders", tags=["Orders"])
review_router = APIRouter(prefix="/reviews", tags=["Reviews"])

@book_router.get("/sorted/", response_model=List[Book])
async def get_books_sorted_by_title(
    session: Session = Depends(get_session)
) -> List[Book]:
    statement = select(Book).order_by(Book.title.asc())   
    books = session.exec(statement).all()
    return books

@book_router.get("/search/", response_model=List[Book])
async def search_books_by_title(
    title: str = Query(..., min_length=2, description="Название книги"),
    session: Session = Depends(get_session)
):
    statement = select(Book)
    all_books = session.exec(statement).all()
    
    search_term = title.lower().strip()
    results = []
    
    for book in all_books:
        if search_term in book.title.lower():
            results.append(book)
    
    if not results:
        raise HTTPException(
            status_code=404,
            detail=f"Книги с названием, содержащим '{title}', не найдены"
        )
    
    return results

@book_router.get("/", response_model=List[Book])
async def get_all_books(session: Session = Depends(get_session)):
    statement = select(Book).order_by(Book.title)
    books = session.exec(statement).all()
    return books

@book_router.get("/{book_id}", response_model=Book)
async def get_book(book_id: int, session: Session = Depends(get_session)) -> Book:
    statement = select(Book).where(Book.id == book_id)
    book = session.exec(statement).first()
    
    if not book:
        raise HTTPException(
            status_code=404,
            detail=f"Книга с ID {book_id} не найдена"
        )
    
    return book

@book_router.post("/", response_model=Book, status_code=201)
async def create_book(book: Book, session: Session = Depends(get_session)) -> Book:
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@book_router.delete("/{book_id}", status_code=204)
async def delete_book(book_id: int, session: Session = Depends(get_session)):
    statement = select(Book).where(Book.id == book_id)
    book = session.exec(statement).first()
    
    if not book:
        raise HTTPException(
            status_code=404,
            detail=f"Книга с ID {book_id} не найдена"
        )
    
    session.delete(book)
    session.commit()

@book_router.put("/{book_id}", response_model=Book)
async def update_book(book_id: int, updated_book: Book, session: Session = Depends(get_session)) -> Book:
    statement = select(Book).where(Book.id == book_id)
    book = session.exec(statement).first()
    
    if not book:
        raise HTTPException(
            status_code=404,
            detail=f"Книга с ID {book_id} не найдена"
        )
    
    book_data = updated_book.dict(exclude_unset=True)
    for key, value in book_data.items():
        setattr(book, key, value)
    
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@order_router.get("/", response_model=List[Order])
async def get_all_orders(session: Session = Depends(get_session)) -> List[Order]:
    statement = select(Order)
    orders = session.exec(statement).all()
    return orders

@order_router.get("/{order_id}", response_model=Order)
async def get_order(order_id: int, session: Session = Depends(get_session)) -> Order:
    statement = select(Order).where(Order.id == order_id)
    order = session.exec(statement).first()
    
    if not order:
        raise HTTPException(
            status_code=404,
            detail=f"Заказ с ID {order_id} не найден"
        )
    
    return order

from typing import List, Dict, Any

@order_router.get("/{order_id}/books", response_model=List[Dict[str, Any]])
async def get_order_books(order_id: int, session: Session = Depends(get_session)):
    statement = select(Order).where(Order.id == order_id)
    order = session.exec(statement).first()  
    if not order:
        raise HTTPException(
            status_code=404,
            detail=f"Заказ с ID {order_id} не найден"
        )
    
    return order.books

@order_router.get("/{order_id}/total")
async def get_order_total(order_id: int, session: Session = Depends(get_session)):
    statement = select(Order).where(Order.id == order_id)
    order = session.exec(statement).first()
    if not order:
        raise HTTPException(
            status_code=404,
            detail=f"Заказ с ID {order_id} не найден"
        )
    
    return order.total

@order_router.get("/{order_id}/status")
async def get_order_status(order_id: int, session: Session = Depends(get_session)):
    statement = select(Order).where(Order.id == order_id)
    order = session.exec(statement).first()
    if not order:
        raise HTTPException(
            status_code=404,
            detail=f"Заказ с ID {order_id} не найден"
        )
    
    return order.status

@order_router.post("/", response_model=Order, status_code=201)
async def create_order(order: Order, session: Session = Depends(get_session)) -> Order:
    session.add(order)
    session.commit()
    session.refresh(order)
    return order

@order_router.delete("/{order_id}", status_code=204)
async def delete_order(order_id: int, session: Session = Depends(get_session)):
    statement = select(Order).where(Order.id == order_id)
    order = session.exec(statement).first()
    
    if not order:
        raise HTTPException(
            status_code=404,
            detail=f"Заказ с ID {order_id} не найден"
        )
    
    session.delete(order)
    session.commit()

@review_router.get("/", response_model=List[Review])
async def get_all_reviews(session: Session = Depends(get_session)) -> List[Review]:
    statement = select(Review)
    reviews = session.exec(statement).all()
    return reviews

@review_router.get("/{review_id}", response_model=Review)
async def get_review(review_id: int, session: Session = Depends(get_session)) -> Review:
    statement = select(Review).where(Review.id == review_id)
    review = session.exec(statement).first()
    
    if not review:
        raise HTTPException(
            status_code=404,
            detail=f"Отзыв с ID {review_id} не найден"
        )
    
    return review

@review_router.get("/book/{book_id}", response_model=List[Review])
async def get_reviews_for_book(book_id: int, session: Session = Depends(get_session)) -> List[Review]:
    statement = select(Review).where(Review.id_book == book_id)
    reviews = session.exec(statement).all()
    return reviews

@review_router.post("/", response_model=Review, status_code=201)
async def create_review(review: Review, session: Session = Depends(get_session)) -> Review:
    session.add(review)
    session.commit()
    session.refresh(review)
    return review

@review_router.delete("/{review_id}", status_code=204)
async def delete_review(review_id: int, session: Session = Depends(get_session)):
    statement = select(Review).where(Review.id == review_id)
    review = session.exec(statement).first()
    
    if not review:
        raise HTTPException(
            status_code=404,
            detail=f"Отзыв с ID {review_id} не найден"
        )
    
    session.delete(review)
    session.commit()

@review_router.put("/{review_id}", response_model=Review)
async def update_review(review_id: int, updated_review: Review, session: Session = Depends(get_session)) -> Review:
    statement = select(Review).where(Review.id == review_id)
    review = session.exec(statement).first()
    
    if not review:
        raise HTTPException(
            status_code=404,
            detail=f"Отзыв с ID {review_id} не найден"
        )
    
    review_data = updated_review.dict(exclude_unset=True)
    for key, value in review_data.items():
        setattr(review, key, value)
    
    session.add(review)
    session.commit()
    session.refresh(review)
    return review