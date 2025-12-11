from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from typing import List
from models.sales import Sale
from database.connection import get_session

sale_router = APIRouter(
    tags=["Sale"]
)

@sale_router.get("/", response_model=List[Sale])
async def retrieve_all_sales(session: Session = Depends(get_session)) -> List[Sale]:
    statement = select(Sale)
    sales = session.exec(statement).all()
    return sales

@sale_router.get("/{sale_id}", response_model=Sale)
async def retrieve_sale(sale_id: int, session: Session = Depends(get_session)) -> Sale:
    statement = select(Sale).where(Sale.id == sale_id)
    sale = session.exec(statement).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Скидка с ID {sale_id} не найдена"
        )
    return sale

@sale_router.post("/", response_model=Sale, status_code=status.HTTP_201_CREATED)
async def create_sale(sale: Sale, session: Session = Depends(get_session)) -> Sale:
    session.add(sale)
    session.commit()
    session.refresh(sale)
    return sale

@sale_router.delete("/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_sale(sale_id: int, session: Session = Depends(get_session)):
    statement = select(Sale).where(Sale.id == sale_id)
    sale = session.exec(statement).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Скидка с ID {sale_id} не найдена"
        )
    session.delete(sale)
    session.commit()

@sale_router.put("/{sale_id}", response_model=Sale)
async def update_sale(sale_id: int, updated_sale: Sale, session: Session = Depends(get_session)) -> Sale:
    statement = select(Sale).where(Sale.id == sale_id)
    sale = session.exec(statement).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Скидка ID {sale_id} не найдена"
        )
    
    sale_data = updated_sale.dict(exclude_unset=True)
    for key, value in sale_data.items():
        setattr(sale, key, value)
    
    session.add(sale)
    session.commit()
    session.refresh(sale)
    return sale