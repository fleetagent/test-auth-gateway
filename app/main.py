from fastapi import FastAPI
from app.routers import auth, users, health

app = FastAPI(title="Auth Gateway", version="1.2.0")

app.include_router(health.router, tags=["health"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
