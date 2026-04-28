from sqlalchemy import Column,Integer,String,Boolean
from src.utils.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name= Column(String, nullable=False)
    username= Column(String, unique=True,nullable=False)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String,nullable=False)
    

    