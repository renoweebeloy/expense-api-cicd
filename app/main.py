import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.logic import calculate_remaining_budget

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

app = FastAPI(title="Expense Tracker API", version=APP_VERSION)

items = [
    {"id": 1, "title": "Lunch", "amount": 85.0}
]

class ExpenseCreate(BaseModel):
    title: str
    amount: float

@app.get("/health")
def health_check():
    return {"status": "ok", "version": APP_VERSION}

@app.get("/api/expenses")
def get_expenses():
    return {"items": items, "count": len(items)}

@app.post("/api/expenses", status_code=201)
def add_expense(expense: ExpenseCreate):
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")
    new_item = {"id": len(items) + 1, "title": expense.title, "amount": expense.amount}
    items.append(new_item)
    return new_item

@app.get("/api/budget")
def check_budget(allowance: float):
    amounts = [item["amount"] for item in items]
    remaining = calculate_remaining_budget(allowance, amounts)
    return {"allowance": allowance, "remaining": remaining}
@app.get("/")
def root():
    return {"message": "Expense Tracker API is running", "docs": "/docs"}