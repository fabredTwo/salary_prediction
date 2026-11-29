from fastapi import FastAPI
from fastapi.responses import FileResponse

from app import SalaryRequest, predict

app = FastAPI()


@app.get("/")
def home():
    return FileResponse("index_azure.html")


@app.get("/health")
def healthcheck():
    return {"message": "CI/CD Backend Azure funcionando - Version 2"}


@app.post("/predict")
def predict_salary(request: SalaryRequest):
    return predict(request)
