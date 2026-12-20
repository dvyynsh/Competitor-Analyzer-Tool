from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Competitor Analyzer API is running 🚀"
    }