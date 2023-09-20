from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import login, upload, download, user
import os, gridfs, pika, json
from pymongo import MongoClient

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(login.router)
app.include_router(upload.router)
app.include_router(user.router)
app.include_router(download.router)

@app.get("/")
def root():
    return {"message": "Welcome to our video to mp3 converter application"}