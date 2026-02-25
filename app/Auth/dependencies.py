from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from app.Core.Config import SECRET_KEY, ALGORITHM
from app.Core.database import get_db
from app.models.users import User
from app.repositories.user_repository import UserRepository
from app.repositories.product_repository import ProductRepository
from app.services.auth_service import AuthService
from app.services.Product_service import ProductService


oauth2_optional = OAuth2PasswordBearer(
    tokenUrl="auth/login",
    auto_error=False
)


def get_current_user_optional(
    token: str | None = Depends(oauth2_optional),
    db: Session = Depends(get_db)
):
    if not token:
        return None

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
    except JWTError:
        return None

    return db.query(User).filter(User.id == user_id).first()


# ---------- REPOSITORIES ----------

def get_user_repo(db: Session = Depends(get_db)):
    return UserRepository(db)


def get_product_repo(db: Session = Depends(get_db)):
    return ProductRepository(db)


# ---------- SERVICES ----------

def get_auth_service(repo: UserRepository = Depends(get_user_repo)):
    return AuthService(repo)


def get_product_service(
    repo: ProductRepository = Depends(get_product_repo)
):
    return ProductService(repo)


