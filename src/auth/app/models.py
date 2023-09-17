from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key= True, nullable= False)
    email = Column(String(40), unique= True, nullable= False)
    password = Column(String(255), nullable= False)
    created_at = Column(TIMESTAMP(timezone=True), nullable= False, server_default= text("now()"))