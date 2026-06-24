from fastapi import FastAPI
from app.services.pipeline import execute_pipeline, format_result
from pydantic import BaseModel

app = FastAPI()


class GenerateRequest(BaseModel):
    task: str


@app.post("/generate")
def generate(request: GenerateRequest):
    result = execute_pipeline({"task": request.task})
    return format_result(result, request.task)
