from fastapi import HTTPException, status

def validate_exists(instance, detail_message="No record found."):
    if instance is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail_message
        )
    return instance