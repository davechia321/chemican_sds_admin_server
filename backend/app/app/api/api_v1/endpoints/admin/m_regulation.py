from typing import Any, Optional, List

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "",
    response_model=schemas.MRegulationsWithTotal,
)
def read_regulations(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    q: Optional[str] = None,
    law_id: Optional[int] = None,
    law_ids: Optional[List[int]] = Query(None),
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve regulations list.

    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        q: Search query (searches in name, name_ja, name_en)
        law_id: Filter by single law ID
        law_ids: Filter by multiple law IDs

    Returns:
        Total count and list of regulations
    """
    regulations = crud.m_regulation.get_multi(
        db,
        skip=skip,
        limit=limit,
        search=q,
        law_id=law_id,
        law_ids=law_ids,
    )
    total = crud.m_regulation.count(db, search=q, law_id=law_id, law_ids=law_ids)
    return {"total": total, "items": regulations}


@router.get("/{id}", response_model=schemas.MRegulation)
def read_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get regulation by ID.

    Args:
        id: Regulation ID

    Returns:
        Regulation object
    """
    return get_object_or_404(
        crud.m_regulation.get_by_id,
        db,
        id,
        "Regulation not found"
    )
