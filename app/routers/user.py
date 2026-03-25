from fastapi import APIRouter,Depends
from app.schemas import users
from app.databases.database import session
from app.models.user import User
from app.utils.exception import validate_exists
router=APIRouter(tags=["Users"])

@router.post("/users/")
def create_user(user:users.CreateUser=Depends()):
    session.add(User(Name=user.name,Surname=user.surname,Phone=user.phone))
    session.commit()
    return {"Message ": "User is created."}

@router.get("/users/")
def read_user(user:users.ReadUser=Depends()):
    us=session.query(User).filter(User.Id==user.id).first()
    validate_exists(us)
    return {"Message": f"{us.Name} {us.Surname} {us.Phone}"}

@router.put("/users/")
def update_user(user:users.UpdateUser=Depends()):
    us=session.query(User).filter(User.Id==user.id).first()
    validate_exists(us)
    us.Name=user.new_name
    us.Surname=user.new_surname
    us.Phone=user.new_phone
    session.commit()
    return {"Message ": "User is updated."}

@router.delete("/users/")
def delete_user(user:users.DeleteUser=Depends()):
    us=session.query(User).filter(User.Id==user.id).first()
    validate_exists(us)
    session.delete(us)
    session.commit()
    return {"Message ": "User is deleted."}