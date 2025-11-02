from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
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
    Retrieve laws.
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
    """
    law = db.query(models.MLaw).filter(models.MLaw.id == id).first()
    if not law:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Law not found")
    return law
