from fastapi import APIRouter
from app.schemas.movie_schema import Movie
from app.services.movie_service import *

router = APIRouter(prefix="/movies", tags=["Filmes"])

@router.post("/")
def create(movie: Movie):
    return create_movie_service(movie)

@router.get("/")
def get_all():
    return get_all_movies_service()

@router.get("/{id}")
def get_by_id(id: str):
    return get_movie_by_id_service(id)

@router.put("/{id}")
def update(id: str, movie: Movie):
    return update_movie_service(id, movie)

@router.delete("/{id}")
def delete(id: str):
    return delete_movie_service(id)