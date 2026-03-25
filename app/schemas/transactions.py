from pydantic import BaseModel

class CreateTransaction(BaseModel):
    user_id:int
    book_id:int
    description:str