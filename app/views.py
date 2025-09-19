from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from accounts.auth_bearer import JWTBearer
from .models import Income, Expense, CategoryEnum
from .schemas import IncomeCreateSchema, IncomeSchema, ExpenseCreateSchema, ExpenseSchema
from datetime import datetime

app_route = APIRouter(
    prefix="/finance",
    tags=["finance"],
    dependencies=[Depends(JWTBearer())]  
)


@app_route.post("/income/", response_model=IncomeSchema, status_code=status.HTTP_201_CREATED)
def create_income(income: IncomeCreateSchema, db: Session = Depends(get_db), token: str = Depends(JWTBearer())):
    from accounts.auth_handler import decode_jwt
    user_id = decode_jwt(token)["user_id"]
    db_income = Income(
        amount=income.amount,
        description=income.description,
        category=CategoryEnum.INCOME,
        user_id=user_id,
        created_at=datetime.now()
    )
    db.add(db_income)
    db.commit()
    db.refresh(db_income)
    return db_income

@app_route.get("/income/", response_model=List[IncomeSchema])
def list_incomes(db: Session = Depends(get_db), token: str = Depends(JWTBearer())):
    from accounts.auth_handler import decode_jwt
    user_id = decode_jwt(token)["user_id"]
    return db.query(Income).filter(Income.user_id == user_id).all()


@app_route.post("/expense/", response_model=ExpenseSchema, status_code=status.HTTP_201_CREATED)
def create_expense(expense: ExpenseCreateSchema, db: Session = Depends(get_db), token: str = Depends(JWTBearer())):
    from accounts.auth_handler import decode_jwt
    user_id = decode_jwt(token)["user_id"]
    db_expense = Expense(
        amount=expense.amount,
        description=expense.description,
        category=CategoryEnum.EXPENSE,
        user_id=user_id,
        created_at=datetime.now()
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

@app_route.get("/expense/", response_model=List[ExpenseSchema])
def list_expenses(db: Session = Depends(get_db), token: str = Depends(JWTBearer())):
    from accounts.auth_handler import decode_jwt
    user_id = decode_jwt(token)["user_id"]
    return db.query(Expense).filter(Expense.user_id == user_id).all()


@app_route.get("/summary/")
def summary(db: Session = Depends(get_db), token: str = Depends(JWTBearer())):
    from accounts.auth_handler import decode_jwt
    user_id = decode_jwt(token)["user_id"]
    total_income = sum([i.amount for i in db.query(Income).filter(Income.user_id==user_id).all()])
    total_expense = sum([e.amount for e in db.query(Expense).filter(Expense.user_id==user_id).all()])
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense
    }