from fastapi import APIRouter, Depends,status,Request
from src.user.dtos import UserCreateDto,UserResponseSchema,loginSchema
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.user import controller




user_routes = APIRouter(prefix="/users")


@user_routes.post("/register",status_code=status.HTTP_201_CREATED,response_model=UserResponseSchema)
def Register_user(body:UserCreateDto, db:Session=Depends(get_db)):
    return controller.register(body,db)


@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login(body:loginSchema,db:Session=Depends(get_db)):
    return controller.login(body,db)


@user_routes.get("/isauth",status_code=status.HTTP_200_OK)
def isAuth(request:Request,db:Session=Depends(get_db)):
    return controller.isAuthenticated(request,db)



    
    



