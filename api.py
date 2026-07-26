from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from multi_agent import run_pipeline

app = FastAPI(
    title="Yasir AI Studio",
    description="Multi-Agent Writer and Editor API",
    version="1.0.0",
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TopicRequest(BaseModel):
    topic: str


@app.get("/")
def root():
    return {
        "message": "Welcome to Yasir AI Studio",
        "status": "API is running",
    }


@app.post("/generate")
def generate_content(request: TopicRequest):
    result = run_pipeline(request.topic)

    return result