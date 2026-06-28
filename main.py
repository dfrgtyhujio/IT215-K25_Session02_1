from fastapi import FastAPI

app = FastAPI()
students = ["An", "Bình", "Cường"]

@app.get("/students")
def get_students():
    return students