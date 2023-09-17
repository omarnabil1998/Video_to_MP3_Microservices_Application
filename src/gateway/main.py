from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import login, upload, download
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

'''
client = MongoClient("mongodb://host.minikube.internal:27017/videos")
print('🚀 Connected to MongoDB...')
db = client["videos"]

fs_videos = gridfs.GridFS(db)
connection = pika.BlockingConnection(pika.ConnectionParameters("rabbitmq_host"))
channel = connection.channel()
'''