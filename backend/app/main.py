from fastapi import FastAPI
from pydantic import BaseModel

from backend.app.services.llm_service import generate_code


app = FastAPI(
    title="CodeCraft AI",
    description="AI-powered software development assistant",
    version="0.1.0"
)


class CodeRequest(BaseModel):
    prompt: str


@app.get("/")
def root():
    return {
        "name": "CodeCraft AI",
        "status": "running",
        "version": "0.1.0"
    }


@app.post("/generate")
def generate(request: CodeRequest):

    code = generate_code(request.prompt)

    return {
        "prompt": request.prompt,
        "code": code
    }