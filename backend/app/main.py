from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import get_db

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "FastAPI backend is running"}


@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"status": "Database connected successfully"}