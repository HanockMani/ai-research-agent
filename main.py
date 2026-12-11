from fastapi import FastAPI
from pydantic import BaseModel

class ResearchRequest(BaseModel):
    topic: str
    level: str = "beginner"
    max_results: int = 5
    include_sources: bool = True

app = FastAPI()

@app.get('/')
def home():
    return {"message": "Welcome to my AI Research Agent!"}

@app.get('/health')
def health():
    return {
        "health": "Application is healthy",
        "application": "AI Research Agent"
    }

@app.get('/about')
def about():
    return {
        "application": "AI Research Agent",
        "about": "An AI powered research agent"
    }

@app.get('/research/{topic}')
def research(topic: str):
    return {
        "topic": topic,
        "message": f"Research has started on {topic}"
    }

@app.post('/research')
def create_research(data: ResearchRequest):
    return {
        "message": "Research request received",
        "topic": data.topic,
        "level": data.level,
        "max_results": data.max_results,
        "include_sources": data.include_sources,
        "status": "pending"
    }

@app.get('/search')
def search(topic: str, level: str = "beginner", max_results: int = 5):
    return {
        "topic": topic,
        "level": level,
        "max_results": max_results
    }

@app.get('/users/{user_id}/posts')
def get_user_posts(user_id: int, limit: int = 5):
    return {
        "user_id": user_id,
        "limit": limit
    }