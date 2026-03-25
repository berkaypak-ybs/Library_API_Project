from pydantic import BaseModel

class CreateUser(BaseModel):
    name:str
    surname:str
    phone:int

class ReadUser(BaseModel):
    id:int

class UpdateUser(BaseModel):
    id:int
    new_name:str
    new_surname:str
    new_phone:str

class DeleteUser(BaseModel):
    id:int