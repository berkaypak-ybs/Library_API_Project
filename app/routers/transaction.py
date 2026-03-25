from fastapi import Depends,APIRouter
from app.models.transaction import Transaction
from app.schemas import transactions
from app.databases.database import session
from app.models.book import Book
from app.utils.exception import validate_exists
router=APIRouter(tags=["Transactions"])

@router.post("/transactions/borrow")
def borrow_book(transaction: transactions.CreateTransaction = Depends()):
    db_book = session.query(Book).filter(Book.Id == transaction.book_id).first()
    validate_exists(db_book)
    if not db_book.Status:
        return {"Message": "Book is already borrowed by someone else."}
    session.add(Transaction(UserId=transaction.user_id, BookId=transaction.book_id, Description=transaction.description))
    db_book.Status = False
    session.commit()
    return {"Message": "Book is borrowed successfully."}

@router.post("/transactions/return")
def return_book(transaction: transactions.CreateTransaction = Depends()):
    db_book = session.query(Book).filter(Book.Id == transaction.book_id).first()
    validate_exists(db_book)
    if db_book.Status:
        return {"Message": "This book is already in the library."}
    session.add(Transaction(UserId=transaction.user_id, BookId=transaction.book_id, Description=transaction.description))
    db_book.Status = True
    session.commit()
    return {"Message": "Book is returned successfully."}
          
