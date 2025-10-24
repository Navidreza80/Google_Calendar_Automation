from fastapi import FastAPI

from app.routers import calendar_router
app = FastAPI()


@app.get("/")
def root():
    return {"status": "running"}

app.include_router(calendar_router.router)