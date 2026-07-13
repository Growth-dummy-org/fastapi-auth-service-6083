from fastapi import FastAPI

from . import store
from .models import Auth

# build variant 4
app = FastAPI(title="Auth service", version="0.1.4")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/auths")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/auths")
def create(item: Auth):
    store.add(item.name)
    return item
