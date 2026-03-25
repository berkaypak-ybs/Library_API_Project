from pydantic import BaseModel

class CreateBook(BaseModel):
    name:str
    page:int
    author_id:int
    category_id:int
    status:bool

class ReadBook(BaseModel):
    id:int

class UpdateBook(BaseModel):
    id:int
    new_name:str
    new_page:str
    new_status:bool

class DeleteBook(BaseModel):
    id:int
    