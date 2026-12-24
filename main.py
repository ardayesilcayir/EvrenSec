from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
from transformers import pipeline

app = FastAPI()

# Security detection pipeline (placeholder)
security_detector = pipeline("text-classification", model="bert-base-uncased")

class InputData(BaseModel):
    text: str

@app.post("/detect")
def detect_security_risk(data: InputData):
    # Simulate security detection
    result = security_detector(data.text)
    return {"risk": result[0]["label"], "score": result[0]["score"]}

@app.get("/")
def read_root():
    return {"message": "EvrenSec is running!"}