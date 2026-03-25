from fastapi import APIRouter,Depends
from app.schemas import authors
from app.databases.database import session
from app.models.author import Author
from app.utils.exception import validate_exists
router=APIRouter(tags=["Authors"])

@router.post("/authors/")
def create_author(author:authors.CreateAuthor=Depends()):
    session.add(Author(Name=author.name,Surname=author.surname))
    session.commit()
    return {"Message ": "Author is created."}

@router.get("/authors/")
def read_author(author:authors.ReadAuthor=Depends()):
   auth= session.query(Author).filter(Author.Id==author.id).first()
   validate_exists(auth)
   return {"Message": f"{auth.Name} {auth.Surname}"}

@router.put("/authors/")
def update_author(author:authors.UpdateAuthor=Depends()):
    auth= session.query(Author).filter(Author.Id==author.id).first()
    validate_exists(auth)
    auth.Name=author.new_name
    auth.Surname=author.new_surname
    session.commit()
    return {"Message ": "Author is updated."}

@router.delete("/authors/")
def delete_author(author:authors.DeleteAuthor=Depends()):
    auth= session.query(Author).filter(Author.Id==author.id).first()
    validate_exists(auth)
    session.delete(auth)
    session.commit()
    return {"Message": "Author is deleted."}

