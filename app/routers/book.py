from fastapi import APIRouter,Depends
from app.schemas import books
from app.databases.database import session
from app.models.book import Book
from app.utils.exception import validate_exists
from app.models.author import Author
from app.models.category import Category
router=APIRouter(tags=["Books"])

@router.post("/books/")
def create_book(book:books.CreateBook=Depends()):
    auth = session.query(Author).filter(Author.Id == book.author_id).first()
    validate_exists(auth)
    cat = session.query(Category).filter(Category.Id == book.category_id).first()
    validate_exists(cat)
    session.add(Book(Name=book.name,Page=book.page,AuthorId=book.author_id,CategoryId=book.category_id,Status=book.status))
    session.commit()
    return {"Message ": "Book is created."}

@router.get("/books/")
def read_book(book:books.ReadBook=Depends()):
    bk=session.query(Book).filter(Book.Id==book.id).first()
    validate_exists(bk)
    return {"Message": f"{bk.Name} | Sayfa: {bk.Page} | Durum: {bk.Status} |Kategrori: {bk.category.Name}"}


@router.put("/books/")
def update_book(book:books.UpdateBook=Depends()):
    bk= session.query(Book).filter(Book.Id==book.id).first()
    validate_exists(bk)
    bk.Name=book.new_name
    bk.Page=book.new_page
    bk.Status=book.new_status
    session.commit()
    return {"Message ": "Book is updated."}

@router.delete("/books/")
def delete_book(book:books.DeleteBook=Depends()):
    bk=session.query(Book).filter(Book.Id==book.id).first()
    validate_exists(bk)
    session.delete(bk)
    session.commit()
    return {"Message ": "Book is deleted."}