from sqlalchemy import Column,String,Integer,Boolean,ForeignKey
from app.databases.database import Base
from sqlalchemy.orm import relationship

class Book(Base):
    __tablename__="Books"
    Id=Column(Integer,primary_key=True,autoincrement=True)
    Name=Column(String(100))
    Page=Column(Integer)
    AuthorId=Column(Integer,ForeignKey("Authors.Id",ondelete="SET NULL"),nullable=True)
    CategoryId=Column(Integer,ForeignKey("Categories.Id", ondelete="SET NULL"),nullable=True)
    Status=Column(Boolean)
    category = relationship("Category", back_populates="books")
    author=relationship("Author",back_populates="books")
    transactions = relationship("Transaction", back_populates="book")
