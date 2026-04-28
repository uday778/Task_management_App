

from pydantic import BaseModel, EmailStr


class UserCreateDto(BaseModel):
    name: str
    username: str
    email: EmailStr
    hashed_password: str


class UserResponseSchema(BaseModel):
    name: str
    username: str
    email: EmailStr
    id:int

class loginSchema(BaseModel):
    email:str
    password:str


   