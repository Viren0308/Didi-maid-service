from fastapi import FastAPI, Depends
from .database import engine,Base,get_db
from .import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="maid service API -postgres connected")

@app.get("/")
def root():
    return{"message":"connected to postgres "}

@app.get("/health")
def health(db=Depends(get_db)):
    return{"status":"ok"}


