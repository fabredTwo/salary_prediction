from fastapi import FastAPI
from fastapi.responses import FileResponse

from app import SalaryRequest, predict

app = FastAPI()


@app.get("/")
def home():
    return FileResponse("index_azure.html")


@app.get("/health")
def healthcheck():
    return {"message": "Salary Prediction API Azure activa"}


@app.post("/predict")
def predict_salary(request: SalaryRequest):
    return predict(request)
