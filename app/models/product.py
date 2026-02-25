from sqlalchemy import (
    Column, Integer, String, Float,
    ForeignKey, DateTime, Boolean
)
from datetime import datetime
from app.Core.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)

    # jis user ne product create ki
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    # 0 = rejected, 1 = draft, 2 = published
    status = Column(Integer, default=1, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
