from fastapi import FastAPI

app = FastAPI(title="Student API")

students = [
    {"id": 1, "name": "Aarav", "course": "CSE"},
    {"id": 2, "name": "Diya", "course": "CSE"}
]

@app.get("/")
def home():
    return {
        "application": "Student API",
        "framework": "FastAPI",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/students")
def get_students():
    return students