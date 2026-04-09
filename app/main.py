from fastapi import FastAPI
from .routers import movie_router

app = FastAPI(
    title="P1 Lab de Backend",
    description="CRUD de filmes usando FastAPI e MongoDB",
    version="1.0.0"
)

app.include_router(movie_router.router)