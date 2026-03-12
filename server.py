from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Music Server Running"}

@app.get("/generate")
def generate(prompt: str):
    return {"prompt": prompt, "music": "generated"}
