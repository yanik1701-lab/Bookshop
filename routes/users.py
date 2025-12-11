from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from models.users import User, UserSignIn
from database.connection import get_session

user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.post("/signup")
async def sign_user_up(
    user: User, 
    session: Session = Depends(get_session)  
) -> dict:
    
    statement = select(User).where(User.email == user.email)
    existing_user = session.exec(statement).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with email provided exists already."
        )
    

    statement = select(User).where(User.username == user.username)
    existing_user = session.exec(statement).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with username provided exists already."
        )
    

    session.add(user)
    session.commit()
    session.refresh(user)  
    
    return {
        "message": "User created successfully",
        "user_id": user.id,
        "username": user.username
    }

@user_router.post("/signin")
async def sign_user_in(
    user: UserSignIn, 
    session: Session = Depends(get_session)  
) -> dict:
    statement = select(User).where(User.email == user.email)
    user_exist = session.exec(statement).first()
    
    if not user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with email does not exist."
        )
    
    if user_exist.password == user.password:
        return {
            "message": "User signed in successfully.",
            "user_id": user_exist.id,
            "username": user_exist.username
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid details passed."
    )

@user_router.get("/")
async def get_all_users(
    session: Session = Depends(get_session) 
) -> dict:
    statement = select(User)
    users = session.exec(statement).all()
    
    return {
        "users": [
            {
                "id": user.id,
                "email": user.email,
                "username": user.username
            }
            for user in users
        ]
    }

@user_router.get("/{user_id}")
async def get_user(
    user_id: int, 
    session: Session = Depends(get_session) 
) -> dict:
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )
    
    return {
        "id": user.id,
        "email": user.email,
        "username": user.username,
        "orders": user.orders or []
    }