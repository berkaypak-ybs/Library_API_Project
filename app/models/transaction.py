from sqlalchemy import Column,Integer,Boolean,String,ForeignKey
from app.databases.database import Base
from sqlalchemy.orm import relationship

class Transaction(Base):
    __tablename__="Transactions"
    Id=Column(Integer,primary_key=True,autoincrement=True)
    UserId=Column(Integer,ForeignKey("Users.Id", ondelete="SET NULL"),nullable=True)
    BookId=Column(Integer,ForeignKey("Books.Id",ondelete="SET NULL"),nullable=True)
    Description=Column(String(100))
    user = relationship("User", back_populates="transactions")
    book = relationship("Book", back_populates="transactions")
    
