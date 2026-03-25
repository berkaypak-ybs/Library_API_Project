from pydantic import BaseModel

class CreateCategory(BaseModel):
    name:str

class ReadCategory(BaseModel):
    id:int

class UpdateCategory(BaseModel):
    id:int
    new_name:str

class DeleteCategory(BaseModel):
    id:int