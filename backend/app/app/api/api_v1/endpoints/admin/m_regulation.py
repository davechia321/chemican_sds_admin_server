from typing import Any, Optional, List

from app import crud, models, schemas
from app.api import deps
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
    Retrieve regulations.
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
    """
    regulation = db.query(models.MRegulation).filter(models.MRegulation.id == id).first()
    if not regulation:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Regulation not found")
    return regulation
