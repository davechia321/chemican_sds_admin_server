from typing import TypeVar, Type, Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


def get_object_or_404(
    crud_method: callable,
    db: Session,
    id: int,
    error_message: str = "Object not found"
) -> ModelType:
    """
    Get an object by ID or raise 404 if not found.

    Args:
        crud_method: CRUD get_by_id method
        db: Database session
        id: Object ID
        error_message: Custom error message

    Returns:
        The object if found

    Raises:
        HTTPException: 404 if object not found
    """
    obj = crud_method(db=db, id=id)
    if not obj:
        raise HTTPException(status_code=404, detail=error_message)
    return obj
