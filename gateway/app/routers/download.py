import os, requests, tempfile
from typing import Union
from fastapi import APIRouter, HTTPException, status, Depends, Request
from fastapi.responses import FileResponse, StreamingResponse
import os, gridfs, pika, json
from pymongo import MongoClient
from bson.objectid import ObjectId
from .. import schemas, utils

client = MongoClient("mongodb://host.minikube.internal:27017/mp3s")
print('🚀 Connected to MongoDB...')
db = client["mp3s"]

fs_mp3s = gridfs.GridFS(db)
connection = pika.BlockingConnection(pika.ConnectionParameters(f"{os.environ.get('RABBIT_SVC_ADDRESS')}"))
channel = connection.channel()

router = APIRouter()

@router.post("/upload")
async def upload(request: Request):

    if not "Authorization" in request.headers:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not Authenticated")
    
    token = request.headers["Authorization"]

    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not Authenticated")
    
    response = requests.post(
        f"http://{os.environ.get('AUTH_SVC_ADDRESS')}/validate", headers={"Authorization": token}
    )
    if response.status_code == 200:
        fid_string = request.query_params["fid"]

        if not fid_string:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="fid is required")

        try:
            out = fs_mp3s.get(ObjectId(fid_string)).read()
            tf_path = tempfile.gettempdir() + f"{fid_string}.mp3"

            with open(tf_path, 'wb') as disk_file:
                disk_file.write(out)
                return FileResponse(disk_file.name, media_type="audio/mpeg")
                #return FileResponse(path=out, filename=f"{fid_string}.mp3")
                #return StreamingResponse(out, media_type="audio/mpeg")
        except Exception as err:
            print(err)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{err}")
    else:
        raise HTTPException(status_code=response.status_code, detail=response.json()["detail"])