from pydantic import BaseModel, Field, ConfigDict, EmailStr
from datetime import date as DateType
from typing import Optional


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1, max_length=50)
    description: Optional[str] = None
    date: Optional[DateType] = None
    payment_method: Optional[str] = None


class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    description: Optional[str]
    date: DateType
    payment_method: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class ExpenseUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1, max_length=50)
    description: Optional[str] = None
    date: Optional[DateType] = None
    payment_method: Optional[str] = None

class ExpensePatch(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    amount: Optional[float] = Field(default=None, gt=0)
    category: Optional[str] = Field(default=None, min_length=1, max_length=50)
    description: Optional[str] = None
    date: Optional[DateType] = None
    payment_method: Optional[str] = Field(default=None, max_length=50)

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str
