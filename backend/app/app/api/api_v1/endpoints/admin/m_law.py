from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "",
    response_model=schemas.MLawsWithTotal,
)
def read_laws(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    q: Optional[str] = None,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve laws list.

    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        q: Search query (searches in name, name_ja, name_en)

    Returns:
        Total count and list of laws
    """
    laws = crud.m_law.get_multi(
        db,
        skip=skip,
        limit=limit,
        search=q,
    )
    total = crud.m_law.count(db, search=q)
    return {"total": total, "items": laws}


@router.get("/{id}", response_model=schemas.MLaw)
def read_law(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get law by ID.

    Args:
        id: Law ID

    Returns:
        Law object
    """
    return get_object_or_404(
        crud.m_law.get_by_id,
        db,
        id,
        "Law not found"
    )
