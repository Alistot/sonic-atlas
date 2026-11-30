from fastapi import FastAPI

app = FastAPI(
    title="Sonic Atlas",
    description="Personal Music Discovery Agent",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "Sonic Atlas",
        "status": "running",
        "message": "Welcome to your music discovery system!"
    }


@app.get("/hello")
def hello():
    return {
        "message": "Hello, Music Explorer!"
    }
