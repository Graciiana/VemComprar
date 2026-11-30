from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import gerar_senha
from app.db import get_session_db
from app.schemas import CriarUser, ResponseUser
from app.models import User

route = APIRouter()

@route.post("/criar", response_model=ResponseUser, status_code=status.HTTP_201_CREATED)
def criar_user(dados_user: CriarUser, session: Annotated[Session, Depends(get_session_db)]):

    stmt = select(User).where(User.email == dados_user.email)
    user = session.execute(stmt).scalar_one_or_none()

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Usuario com esse email já foi cadastrado"
        )

    ## Criar o hash
    dados_user.password = gerar_senha(dados_user.password)
    user_dados = User(**dados_user.model_dump())

    session.add(user_dados)
    session.commit()
    session.refresh(user_dados)

    return user_dados