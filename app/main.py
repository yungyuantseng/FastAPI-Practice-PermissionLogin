from fastapi import FastAPI

from app.router.user_router import router
from app.router.product_router import router as product_router

app = FastAPI()
app.include_router(router)
app.include_router(product_router)