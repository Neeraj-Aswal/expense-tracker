from fastapi import FastAPI

from app.routes import router as expense_router
from app.auth_routes import router as auth_router

app = FastAPI()

app.include_router(expense_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "Expense Tracker API is running"}
