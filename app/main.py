from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI(
    title="AI Study Assistant",
    description="A simple AI study assistant"
)

class ChatRequest(BaseModel):
    message: str = Field(
        ..., 
        min_length=1,
        max_length=2000
    )

class ChatResponse(BaseModel):
    answer: str
    mode: str

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return {
        "answer": f"You said: {request.message}",
        "mode":"placeholder"
    }

@app.get("/")
def root():
    return {
        "message": "Hello, welcome to the AI Study Assistant!"
        }

"""
@app.get("/")
def root():
    return{"message": "Welcome to the AI Study Assistant"}
"""
@app.get("/health")
def health_():
    return {
        "status": "ok",
        "message": "Backend is running"
        }

@app.get("/about")
def about():
    return {
        "project": "AI Study Assistant",
        "developer": "Student",
        "purpose": "Assisting students in their studies using AI"
        }