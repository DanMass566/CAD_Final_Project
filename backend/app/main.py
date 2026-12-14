#Import FastAPI to create REST API
from fastapi import FastAPI

#Create application instance
app = FastAPI(
    title ="GameLogged API",
    description="A personal video game library and tracking application.",
    version="1.0.0"
)

#Root endpoint
@app.get("/")
def home():
    return{
        "message": "Welcome to GameLogged!",
        "status": "API is running"
    }

#Health check endpoint
@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }