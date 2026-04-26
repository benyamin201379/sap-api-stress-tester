from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SAP Demo API")


class BugReport(BaseModel):
    text: str


@app.get("/")
def home():
    return {"message": "SAP API is running"}


@app.post("/predict")
def predict(report: BugReport):
    text = report.text.lower()

    if "crash" in text or "error" in text:
        priority = "High"
        category = "Bug"
    else:
        priority = "Medium"
        category = "Question"

    return {
        "input": report.text,
        "category": category,
        "priority": priority
    }
    