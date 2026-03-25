from fastapi import Depends,APIRouter
from app.models.category import Category
from app.schemas import categories
from app.databases.database import session
from app.utils.exception import validate_exists
router=APIRouter(tags=["Categories"])

@router.post("/categories/")
def create_category(category:categories.CreateCategory=Depends()):
    session.add(Category(Name=category.name))
    session.commit()
    return {"Message ":"Category is created."}

@router.get("/categories/")
def read_category(category:categories.ReadCategory=Depends()):
    cat=session.query(Category).filter(Category.Id==category.id).first()
    validate_exists(cat)
    return {"Message ":cat.Name}

@router.put("/categories/")
def update_category(category:categories.UpdateCategory=Depends()):
    cat= session.query(Category).filter(Category.Id==category.id).first()
    validate_exists(cat)
    cat.Name=category.new_name
    session.commit()
    return {"Message ":"Category is updated."}

@router.delete("/categories/")
def delete_category(category:categories.DeleteCategory=Depends()):
    cat= session.query(Category).filter(Category.Id==category.id).first()
    validate_exists(cat)
    session.delete(cat)
    session.commit()
    return {"Message ":"Category is deleted."}