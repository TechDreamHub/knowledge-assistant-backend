from fastapi import FastAPI
from app.health import router as health_router

app = FastAPI(title="Knowledge Assistant Backend")

app.include_router(health_router)

@app.get("/")
def root():
    return {"message": "Knowledge Assistant Backend"}
