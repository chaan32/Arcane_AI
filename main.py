from random import randint

from fastapi import FastAPI

app = FastAPI(title="Arcane AI Server")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/random", response_model=int)
def random_score() -> int:
    return randint(0, 100)