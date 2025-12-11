from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from typing import List
from models.authors import AuthorApplication
from database.connection import get_session

application_router = APIRouter(prefix="/applications", tags=["Applications"])

@application_router.get("/", response_model=List[AuthorApplication])
async def retrieve_all_applications(session: Session = Depends(get_session)) -> List[AuthorApplication]:
    statement = select(AuthorApplication)
    applications = session.exec(statement).all()
    return applications

@application_router.get("/{application_id}", response_model=AuthorApplication)
async def retrieve_application(application_id: int, session: Session = Depends(get_session)) -> AuthorApplication:
    statement = select(AuthorApplication).where(AuthorApplication.id == application_id)
    application = session.exec(statement).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Заявка с ID {application_id} не найдена"
        )
    
    return application

@application_router.get("/{order_id}/status")
async def get_application_status(order_id: int, session: Session = Depends(get_session)):
    statement = select(AuthorApplication).where(AuthorApplication.id == order_id)
    application = session.exec(statement).first()
    if not application:
        raise HTTPException(
            status_code=404,
            detail=f"Заявка с ID {order_id} не найден"
        )
    
    return application.status

@application_router.post("/", response_model=AuthorApplication, status_code=status.HTTP_201_CREATED)
async def create_application(application: AuthorApplication, session: Session = Depends(get_session)) -> AuthorApplication:
    if not application.status:
        application.status = "На рассмотрении"
    
    session.add(application)
    session.commit()
    session.refresh(application)
    return application

@application_router.delete("/{application_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_application(application_id: int, session: Session = Depends(get_session)):
    statement = select(AuthorApplication).where(AuthorApplication.id == application_id)
    application = session.exec(statement).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Заявка с ID {application_id} не найдена"
        )
    
    session.delete(application)
    session.commit()

@application_router.patch("/{application_id}/status", response_model=AuthorApplication)
async def update_application_status(application_id: int, new_status: str, session: Session = Depends(get_session)) -> AuthorApplication:
    statement = select(AuthorApplication).where(AuthorApplication.id == application_id)
    application = session.exec(statement).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Заявка с ID {application_id} не найдена"
        )
    
    application.status = new_status
    session.add(application)
    session.commit()
    session.refresh(application)
    return application

@application_router.put("/{application_id}", response_model=AuthorApplication)
async def update_application(application_id: int, updated_application: AuthorApplication, session: Session = Depends(get_session)) -> AuthorApplication:
    statement = select(AuthorApplication).where(AuthorApplication.id == application_id)
    application = session.exec(statement).first()
    
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Заявка с ID {application_id} не найдена"
        )
    
    application_data = updated_application.dict(exclude_unset=True)
    for key, value in application_data.items():
        setattr(application, key, value)
    
    session.add(application)
    session.commit()
    session.refresh(application)
    return application