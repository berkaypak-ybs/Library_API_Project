from sqlalchemy import Column,String,Integer
from app.databases.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="Users"
    Id=Column(Integer,primary_key=True,autoincrement=True)
    Name=Column(String(50))
    Surname=Column(String(50))
    Phone=Column(String(10))
    transactions = relationship("Transaction", back_populates="user")