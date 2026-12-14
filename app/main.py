from fastapi import FastAPI

app = FastAPI(
    title = "AI Data Analyst",
    description = "AI-powered conversational data analytics platform",
    version = "0.1.0"
)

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
