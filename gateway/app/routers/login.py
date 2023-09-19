import os, requests
from fastapi import APIRouter, HTTPException, status
from .. import schemas

router = APIRouter()

@router.post("/login")
async def login(credentials: schemas.UserLogin):
    response = requests.post(
        f"http://{os.environ.get('AUTH_SVC_ADDRESS')}/login", json=credentials.model_dump()
    )
    if response.status_code == 200:
        return response.json()
    else:
        raise HTTPException(status_code=response.status_code, detail=f"{response.text}")
