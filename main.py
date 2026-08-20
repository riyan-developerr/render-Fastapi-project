from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message":"Riyan's Fastapi"
    }