from fastapi import FastAPI

app = FastAPI(
    title="FinBase Customer Support Assistant",
    description="AI-powered FinTech customer support assistant",
    version="0.1.0",
)

@app.get("/")
def home():
    return {
        "message": "Welcome to the FinBase Customer Support Assistant!",
        "status": "running",
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
