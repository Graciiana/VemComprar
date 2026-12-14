from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import gerar_acess_token, gerar_senha, verificar_token, verifivcar_senha
from app.db import get_session_db
from app.models import User
from app.schemas import CriarUser, Login, ResponseUser, Token

securyte = HTTPBearer()
route = APIRouter()


@route.post("/criar", response_model=ResponseUser, status_code=status.HTTP_201_CREATED)
def criar_user(
    dados_user: CriarUser, session: Annotated[Session, Depends(get_session_db)]
):

    stmt = select(User).where(User.email == dados_user.email)
    user = session.execute(stmt).scalar_one_or_none()

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Usuario com esse email já foi cadastrado",
        )

    ## Criar o hash
    dados_user.password = gerar_senha(dados_user.password)
    user_dados = User(**dados_user.model_dump())

    session.add(user_dados)
    session.commit()
    session.refresh(user_dados)

    return user_dados

# Rota para logar:
# Estudar e entender mais dessa parte e depois colocar no github

@route.post("/login", response_model=Token)
def login(dados_login: Login, session: Annotated[Session, Depends(get_session_db)]):

    user_existente = session.execute(
        select(User).where(User.email == dados_login.email)
    ).scalar_one_or_none()
    if not user_existente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Email incorreto"
        )
    if not verifivcar_senha(dados_login.password, user_existente.password):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Senha incorrecta/inválida"
        )

    # Gerar token
    acess_token = gerar_acess_token(user_existente.email)
    token = Token(acess_token=acess_token)
   
    return token 

