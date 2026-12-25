from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session
from sqlalchemy import select, desc, func
from typing import List, Optional
from datetime import date as DateType

from app.database import get_db
from app import models, schemas
from app.security import get_current_user

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

@router.get("/", response_model=List[schemas.ExpenseResponse])
def get_expenses(
    category: Optional[str] = None,
    start_date: Optional[DateType] = None,
    end_date: Optional[DateType] = None,
    sort_by: str = Query(default="date", pattern="^(date|amount|title)$"),
    order: str = Query(default="desc", pattern="^(asc|desc)$"),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date cannot be later than end_date"
        )
     
    statement = select(models.Expense).where(
        models.Expense.user_id == current_user.id
)

    if category:
        statement = statement.where(
            models.Expense.category == category
        )

    if start_date:
        statement = statement.where(
            models.Expense.date >= start_date
        )

    if end_date:
        statement = statement.where(
            models.Expense.date <= end_date
        )

    if sort_by == "amount":
        column = models.Expense.amount
    elif sort_by == "title":
        column = models.Expense.title
    else:
        column = models.Expense.date

    if order == "desc":
        statement = statement.order_by(desc(column))
    else:
        statement = statement.order_by(column)

    statement = statement.offset(skip).limit(limit)

    expenses = db.scalars(statement).all()

    return expenses

@router.post("/", response_model=schemas.ExpenseResponse)
def create_expense(
    expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    new_expense = models.Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        description=expense.description,
        date=expense.date,
        payment_method=expense.payment_method,
        user_id=current_user.id
    )

    try:
        db.add(new_expense)
        db.commit()
        db.refresh(new_expense)
    except Exception:
        db.rollback()
        raise

    return new_expense

@router.get("/summary")
def expense_summary(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    result = db.query(
        func.sum(models.Expense.amount),
        func.avg(models.Expense.amount),
        func.count(models.Expense.id)
    ).filter(
        models.Expense.user_id == current_user.id
    ).first()

    total_amount = result[0] or 0
    average_amount = result[1] or 0
    total_count = result[2]

    category_result = db.query(
        models.Expense.category,
        func.sum(models.Expense.amount)
    ).filter(
        models.Expense.user_id == current_user.id
    ).group_by(
        models.Expense.category
    ).all()

    category_totals = {
        category: amount
        for category, amount in category_result
    }

    return {
        "total_expenses": total_count,
        "total_amount": total_amount,
        "average_expense": average_amount,
        "category_wise_spending": category_totals
    }

@router.get("/{expense_id}", response_model=schemas.ExpenseResponse)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id,
        models.Expense.user_id == current_user.id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense

@router.put("/{expense_id}", response_model=schemas.ExpenseResponse)
def update_expense(
    expense_id: int,
    expense_data: schemas.ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id,
        models.Expense.user_id == current_user.id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    expense.title = expense_data.title
    expense.amount = expense_data.amount
    expense.category = expense_data.category
    expense.description = expense_data.description
    expense.date = expense_data.date
    expense.payment_method = expense_data.payment_method

    db.commit()
    db.refresh(expense)

    return expense

@router.patch("/{expense_id}", response_model=schemas.ExpenseResponse)
def patch_expense(
    expense_id: int,
    expense_data: schemas.ExpensePatch,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id,
        models.Expense.user_id == current_user.id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    update_data = expense_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)

    return expense

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id,
        models.Expense.user_id == current_user.id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(expense)
    db.commit()

    return {
        "message": "Expense deleted successfully"
    }