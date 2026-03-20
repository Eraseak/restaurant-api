from fastapi import FastAPI
from app.api.api_router import router as api_router

app = FastAPI(title="Restaurant REST API")

app.include_router(api_router)


@app.get("/")
def root():
    return {"message": "Restaurant API is working"}