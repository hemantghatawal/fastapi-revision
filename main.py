from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message" : "Welcome to the food delivery ordering service!.", "status": "Live"}

