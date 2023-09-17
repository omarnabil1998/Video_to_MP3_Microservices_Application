from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, oauth2

router = APIRouter()

@router.post("/validate")
async def validate(token_data: int = Depends(oauth2.decode_access_token), db: Session = Depends(get_db)):
    current_user = db.query(models.User).filter(models.User.id == token_data.user_id).first()

    if current_user == None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"},
    )
    
    return current_user.id