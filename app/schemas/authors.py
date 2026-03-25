from pydantic import BaseModel

class CreateAuthor(BaseModel):
    name:str
    surname:str

class ReadAuthor(BaseModel):
    id:int

class UpdateAuthor(BaseModel):
    id:int
    new_name:str
    new_surname:str

class DeleteAuthor(BaseModel):
    id:int
