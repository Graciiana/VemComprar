from fastapi import FastAPI
from rotas import route
from app.db import Base, engine

app = FastAPI()

app.include_router(router=route, prefix="/user", tags=["Usuarios"] )
Base.metadata.create_all(engine)