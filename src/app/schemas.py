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