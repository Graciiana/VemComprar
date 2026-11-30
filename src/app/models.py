from datetime import UTC, date, datetime
from enum import Enum as Enumpy

from sqlalchemy import DateTime, String
from sqlalchemy import Enum as sqlEnum
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class RoleEnum(Enumpy):
    USER = "user"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "user"
    id: Mapped[int]= mapped_column(primary_key=True) 
    email: Mapped[str] = mapped_column(String(14), nullable=True, unique=True)
    password: Mapped[str] = mapped_column(String(200), nullable=True)
    role: Mapped[RoleEnum] = mapped_column(sqlEnum(RoleEnum), default=RoleEnum.USER)

    criado_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))
    actualizado_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))

