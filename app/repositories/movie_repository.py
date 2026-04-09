from app.database import db

collection = db["movies"]

def create_movie(movie):
    return collection.insert_one(movie)

def get_all_movies():
    return list(collection.find())

def get_movie_by_id(id):
    return collection.find_one({"_id": id})

def update_movie(id, movie):
    return collection.update_one({"_id": id}, {"$set": movie})

def delete_movie(id):
    return collection.delete_one({"_id": id})