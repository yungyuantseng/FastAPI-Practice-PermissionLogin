from fastapi import FastAPI

from app.router.user_router import router

app = FastAPI()
app.include_router(router)