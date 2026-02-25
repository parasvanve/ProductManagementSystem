from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.users import UserCreate, UserLogin
from app.services.auth_service import AuthService
from app.Core.database import get_db
from app.schemas.users import UserCreate, UserLogin  
from app.Auth.dependencies import get_auth_service 


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup")
def signup(data: UserCreate, db: Session = Depends(get_db),service:AuthService=Depends(get_auth_service)):
    return service.signup(db, data)

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db),service:AuthService=Depends(get_auth_service)):
    token = service.login(db, data)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token}
