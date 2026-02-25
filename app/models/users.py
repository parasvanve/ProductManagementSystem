from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.Core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    role = Column(String(20), default="USER")   # USER / ADMIN
    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)
