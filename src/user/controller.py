
from fastapi import HTTPException,Request,status
from sqlalchemy.orm import Session
from src.user.dtos import UserCreateDto,loginSchema
from src.user.models import User
from pwdlib import PasswordHash
import jwt 
from datetime import datetime,timedelta
from src.utils.settings import settings


password_hash=PasswordHash.recommended()


def get_password_hash(password:str) -> str:
    return password_hash.hash(password)

def register(body: UserCreateDto, db: Session):

    # Check username
    is_user = db.query(User).filter(User.username == body.username).first()
    if is_user:
        
        raise HTTPException(status_code=400, detail="User with this username already exists")
    is_email = db.query(User).filter(User.email == body.email).first()
    if is_email:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    # Hash and save
    hash_password = get_password_hash(body.hashed_password)
    new_user = User(
        name=body.name,
        username=body.username,
        email=body.email,
        hashed_password=hash_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def login(body:loginSchema,db:Session):
    user = db.query(User).filter(User.email == body.email).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")
    if not password_hash.verify(body.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    expire_time= datetime.now()+timedelta(minutes=settings.EXPIRE_TIME)
    token = jwt.encode({
    "_id": user.id,   # <-- ADD THIS
    "email": user.email,
    "username": user.username,
    "exp": expire_time.timestamp()
}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return {"message": "Login successful","token":token}



   