from app.databases.database import connection, Base
from app.models.author import Author
from app.models.book import Book
from app.models.category import Category
from app.models.user import User
from app.models.transaction import Transaction
from fastapi import FastAPI
from app.routers import category,author,user,book,transaction


Base.metadata.create_all(bind=connection)
app=FastAPI(title="Library API")


app.include_router(category.router)
app.include_router(author.router)
app.include_router(user.router)
app.include_router(book.router)
app.include_router(transaction.router)