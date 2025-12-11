from fastapi import FastAPI, Query, HTTPException, APIRouter, status, Depends
from sqlmodel import Session, select
from typing import List
from models.reports import Report
from database.connection import get_session

report_router = APIRouter(prefix="/reports", tags=["Reports"])

@report_router.get("/", response_model=List[Report])
async def retrieve_all_reports(session: Session = Depends(get_session)) -> List[Report]:
    statement = select(Report)
    reports = session.exec(statement).all()
    return reports

@report_router.get("/{report_id}", response_model=Report)
async def retrieve_report(report_id: int, session: Session = Depends(get_session)) -> Report:
    statement = select(Report).where(Report.id == report_id)
    report = session.exec(statement).first()
    
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Отчет с ID {report_id} не найден"
        )
    
    return report

@report_router.post("/", response_model=Report, status_code=status.HTTP_201_CREATED)
async def create_report(report: Report, session: Session = Depends(get_session)) -> Report:
    session.add(report)
    session.commit()
    session.refresh(report)
    return report

@report_router.delete("/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_report(report_id: int, session: Session = Depends(get_session)):
    statement = select(Report).where(Report.id == report_id)
    report = session.exec(statement).first()
    
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Отчет с ID {report_id} не найден"
        )
    
    session.delete(report)
    session.commit()