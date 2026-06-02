from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.config.database import init_db
from app.api.routes.auth_routes import router as auth_router

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("starting up the application")
    # await init_db()
    yield
    print("shutting down the application")

app=FastAPI(
    lifespan=lifespan
)

app.include_router(auth_router)


