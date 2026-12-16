from fastapi import FastAPI
from pydantic import BaseModel , Field
from app.services.chat_service import process_chat

app = FastAPI(
    title = "AI Data Analyst",
    description = "AI-powered conversational data analytics platform",
    version = "0.1.0"
)

class ChatRequest(BaseModel):
    question : str = Field(min_length = 1 , max_length = 2000)

@app.get("/")
def root():
    return {
        "message" : "Welcome to AI Data Analyst" ,
        "status" : "running"
    }

@app.get("/health")
def health_check() :
    return {
        "status" : "running"
    }

@app.post("/chat")
def chat(request : ChatRequest):
    return process_chat(request.question)

