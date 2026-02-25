from fastapi import FastAPI
from app.Core.database import Base, engine
from app.routers import auth, product

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(product.router)


