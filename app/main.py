from fastapi import FastAPI

from app.routers import users

app = FastAPI(title="User Administration API")

app.include_router(users.router)
