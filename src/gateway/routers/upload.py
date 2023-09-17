import os, requests
from typing import Union
from fastapi import APIRouter, HTTPException, status, Depends, Request, UploadFile
import os, gridfs, pika, json
from pymongo import MongoClient
from .. import schemas, utils

client = MongoClient("mongodb://host.minikube.internal:27017/videos")
print('🚀 Connected to MongoDB...')
db = client["videos"]

fs_videos = gridfs.GridFS(db)
connection = pika.BlockingConnection(pika.ConnectionParameters("rabbitmq_host"))
channel = connection.channel()

router = APIRouter()

@router.post("/upload")
async def upload(request: Request, file: Union[UploadFile, None] = None):

    token = request.headers["Authorization"]
    response = requests.post(
        "http://127.0.0.1:8000/validate", headers={"Authorization": token}
    )
    
    user_id = response.text
    if response.status_code == 200:
        err = utils.upload(file, fs_videos, channel, user_id)

        if err:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=err)
        
        return{"message": "Successfully uploaded the video file"}
    else:
        raise HTTPException(status_code=response.status_code, detail=response.json()["detail"])
