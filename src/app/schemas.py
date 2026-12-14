from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

from app.models import RoleEnum


class UserSchema(BaseModel):
    email: EmailStr
    role: RoleEnum = RoleEnum.USER


class CriarUser(UserSchema):
    password: str = Field(max_length=14)


class ActualizarUser(BaseModel):
    email: EmailStr | None = Field(default=None)
    password: str | None = Field(max_length=14, default=None)
    actualizado_em: datetime


class ResponseUser(UserSchema):
    id: int


# Login
class Login(BaseModel):
    email: EmailStr
    password: str = Field(max_length=14)


class Token(BaseModel):
    acess_token: str
    token_type: str = "Bearer"


# produtos


class ProdutoSchema(BaseModel):
    nome: str = Field(min_length=2, max_length=50)
    preco: float
    stock: int = Field(default=0)
    is_active: bool = Field(default=True)


class ProdutoCadastrSchema(ProdutoSchema):
    descricao: str = Field(min_length=2, max_length=100)


class ActualizarProduto(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=50)
    descricao: str | None = Field(default=None, max_length=100)
    preco: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)
    is_active: bool | None = Field(default=None)

class ProdutoResponseSchema(ProdutoCadastrSchema):
    id: int
