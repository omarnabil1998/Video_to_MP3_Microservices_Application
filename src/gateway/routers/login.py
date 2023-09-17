import os, requests
from fastapi import APIRouter, HTTPException, status
from .. import schemas

router = APIRouter()

@router.post("/login")
async def login(credentials: schemas.UserLogin):
    response = requests.post(
        "http://127.0.0.1:8000/login", json=credentials.model_dump()
    )
    if response.status_code == 200:
        return response.json()
    else:
        raise HTTPException(status_code=response.status_code, detail=f"{response.text}")
