from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    """Root endpoint - Health Check"""
    return {"message" : "Welcome to the food delivery ordering service!.", "status": "Live"}

@app.get("/about")
def about():
    """About Endpoint - returns api metadata"""

    return {
        "service": "Food order service",
        "team": "backend platform",
        "region": "asia-south-3"
    }



# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)