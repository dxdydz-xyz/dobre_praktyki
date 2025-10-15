
from fastapi import FastAPI
import csv
from pydantic import BaseModel

app = FastAPI()

# MODELE
class Movie(BaseModel):
    movieId: int
    title: str
    genres: str

class Link(BaseModel):
    movieId: int
    imdbId: str
    tmdbId: str

class Rating(BaseModel):
    userId: int
    movieId: int
    rating: float
    timestamp: int

class Tag(BaseModel):
    userId: int
    movieId: int
    tag: str
    timestamp: int

# FUNKCJE WCZYTUJĄCE
def load_objects_from_csv(path, model_class, field_types):
    objects = []
    with open(path, encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            kwargs = {k: field_types[k](row[k]) for k in field_types}
            obj = model_class(**kwargs)
            objects.append(obj)
    return objects

# ENDPOINTY
@app.get("/")
def read_root() -> str:
    return "Main page"


@app.get("/movies")
def get_movies():
    return [m.__dict__ for m in load_objects_from_csv("../database/movies.csv", Movie, {"movieId": int, "title": str, "genres": str})]


@app.get("/links")
def get_links():
    return [l.__dict__ for l in load_objects_from_csv("../database/links.csv", Link, {"movieId": int, "imdbId": str, "tmdbId": str})]


@app.get("/ratings")
def get_ratings():
    return [r.__dict__ for r in load_objects_from_csv("../database/ratings.csv", Rating, {"userId": int, "movieId": int, "rating": float, "timestamp": int})]


@app.get("/tags")
def get_tags():
    return [t.__dict__ for t in load_objects_from_csv("../database/tags.csv", Tag, {"userId": int, "movieId": int, "tag": str, "timestamp": int})]