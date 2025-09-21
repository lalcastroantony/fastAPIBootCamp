from fastapi import FastAPI

from app.models import models
from app.core.database import engine
from app.api import users, posts

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI CRUD with PostgreSQL", version="1.0.0")


@app.get("/")
async def root():
    return {"message": "FastAPI CRUD with PostgreSQL"}


app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(posts.router, prefix="/posts", tags=["posts"])