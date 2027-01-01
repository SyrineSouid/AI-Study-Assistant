from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi import HTTPException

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

class QuizRequest(BaseModel):
    topic: str = Field(
        ..., 
        min_length=1,
        max_length=100
    )

    num_questions: int = Field(

        default=3,
        ge=1,
        le=10)
    

class SummariseRequest(BaseModel):
    text: str = Field(
        ..., 
        min_length=1,
        max_length=5000
    )
    max_bullets: int = Field(
        default=3,
        ge=1,
        le=5
    )

@app.post("/chat", response_model=ChatResponse)
def chat(request:ChatRequest):
    
    cleaned_message = request.message.strip()
    if not cleaned_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty or whitespace.")
    return{
        
        "answer": f"You said: {cleaned_message}",
        "mode":"placeholder" 
            
    }


@app.post("/quiz")
def generate_quiz(request: QuizRequest):
    questions=[]
    for i in range(1, request.num_questions + 1):
        questions.append({
            "question": f"question {i} about {request.topic}",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A"
        })
    
    return{
        "topic": request.topic,
        "num_questions": request.num_questions,
        "questions": questions,
        "mode": "placeholder"
    }
    

@app.post("/summarise")
def summarise(request: SummariseRequest):
    words = request.text.split()
    return{
        "Summary":[
            "This is a placeholder summary.", "The real AI summary will be generated later."
        ][:request.max_bullets],
        "word_count": len(words),
        "mode": "placeholder"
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