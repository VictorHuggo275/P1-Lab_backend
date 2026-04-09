from bson import ObjectId
from app.repositories.movie_repository import *

def format_movie(movie):
    movie["_id"] = str(movie["_id"])
    return movie

def create_movie_service(movie):
    result = create_movie(movie.model_dump())
    return {"message": "Filme criado", "id": str(result.inserted_id)}

def get_all_movies_service():
    movies = get_all_movies()
    return [format_movie(m) for m in movies]

def get_movie_by_id_service(id):
    movie = get_movie_by_id(ObjectId(id))
    return format_movie(movie) if movie else {"error": "Filme não encontrado"}

def update_movie_service(id, movie):
    update_movie(ObjectId(id), movie.model_dump())
    return {"message": "Filme atualizado"}

def delete_movie_service(id):
    delete_movie(ObjectId(id))
    return {"message": "Filme deletado"}