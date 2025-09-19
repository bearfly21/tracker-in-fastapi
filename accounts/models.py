from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy import ForeignKey, String, Boolean, JSON, Integer, Text, TIMESTAMP, func, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from app.models import Income, Expense

class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(primary_key=True)
    username:Mapped[str] = mapped_column(String)
    password:Mapped[str] = mapped_column(String)
    created_at:Mapped[datetime] = mapped_column(default = datetime.now())

    incomes:Mapped[List["Income"]] = relationship("Income", back_populates="user")
    expenses :Mapped[List["Expense"]]= relationship("Expense", back_populates="user")