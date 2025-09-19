from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy import ForeignKey, String, Boolean, Integer, Text, DECIMAL, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from decimal import Decimal
from sqlalchemy import Enum as SQLEnum
from enum import Enum

class CategoryEnum(str,Enum):
    INCOME = "Доход"
    EXPENSE = "Расход"

class Income(Base):
    __tablename__ = "incomes"

    id:Mapped[int] = mapped_column(primary_key=True)
    amount:Mapped[Decimal] = mapped_column(DECIMAL)
    category: Mapped[CategoryEnum] = mapped_column(SQLEnum(CategoryEnum),default=CategoryEnum.INCOME)
    description:Mapped[str] = mapped_column(Text, nullable=True)
    created_at:Mapped[datetime] = mapped_column(DateTime)

    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    user = relationship("User", back_populates="incomes")


class Expense(Base):
    __tablename__ = "expenses"

    id:Mapped[int] = mapped_column(primary_key=True)
    amount:Mapped[Decimal] = mapped_column(DECIMAL)
    category:Mapped[CategoryEnum] = mapped_column(SQLEnum(CategoryEnum), default=CategoryEnum.EXPENSE)
    description:Mapped[str] = mapped_column(Text, nullable=True)
    created_at:Mapped[datetime] = mapped_column(DateTime)

    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    user = relationship("User", back_populates="expenses")


