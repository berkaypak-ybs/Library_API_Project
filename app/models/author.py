from sqlalchemy import Column,String,Integer
from app.databases.database import Base
from sqlalchemy.orm import relationship

class Author(Base):
    __tablename__="Authors"
    Id=Column(Integer,primary_key=True,autoincrement=True)
    Name=Column(String(50))
    Surname=Column(String(50))
    books = relationship("Book", back_populates="author")