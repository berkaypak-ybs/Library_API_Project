from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

Base=declarative_base()

connection=create_engine("postgresql://postgres:123@db:5432/LibraryDb")
connection.connect()
Session=sessionmaker(bind=connection)
session=Session()
