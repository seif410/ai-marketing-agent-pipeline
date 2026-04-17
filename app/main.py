from fastapi import FastAPI
from app.services.pipeline import execute_pipeline
from pydantic import BaseModel

app = FastAPI()


class GenerateRequest(BaseModel):
    task: str


@app.post("/generate")
def generate(request: GenerateRequest):
    return execute_pipeline({"task": request.task})
