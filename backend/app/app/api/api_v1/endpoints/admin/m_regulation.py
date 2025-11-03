from typing import Any, Optional, List

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, Query, HTTPException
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


@router.post("", response_model=schemas.MRegulation)
def create_regulation(
    *,
    db: Session = Depends(deps.get_db),
    regulation_in: schemas.MRegulationCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new regulation.

    Args:
        regulation_in: Regulation data

    Returns:
        Created regulation object
    """
    regulation = crud.m_regulation.create(db, obj_in=regulation_in)
    return regulation


@router.put("/{id}", response_model=schemas.MRegulation)
def update_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    regulation_in: schemas.MRegulationUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update regulation.

    Args:
        id: Regulation ID
        regulation_in: Regulation update data

    Returns:
        Updated regulation object
    """
    regulation = crud.m_regulation.get_by_id(db, id=id)
    if not regulation:
        raise HTTPException(status_code=404, detail="Regulation not found")
    regulation = crud.m_regulation.update(db, db_obj=regulation, obj_in=regulation_in)
    return regulation


@router.delete("/{id}", response_model=schemas.MRegulation)
def delete_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete regulation.

    Args:
        id: Regulation ID

    Returns:
        Deleted regulation object
    """
    regulation = crud.m_regulation.get_by_id(db, id=id)
    if not regulation:
        raise HTTPException(status_code=404, detail="Regulation not found")

    # Check if regulation is referenced by sds_section15
    from app.models.sds_section15 import SdsSection15
    referenced_count = db.query(SdsSection15).filter(
        (SdsSection15.regulation1_id == id) |
        (SdsSection15.regulation2_id == id) |
        (SdsSection15.regulation3_id == id) |
        (SdsSection15.regulation4_id == id) |
        (SdsSection15.regulation5_id == id)
    ).count()

    if referenced_count > 0:
        raise HTTPException(
            status_code=400,
            detail=f"この規制は{referenced_count}件のSDSレコードに参照されているため削除できません。先に参照を削除してください。"
        )

    regulation = crud.m_regulation.remove(db, id=id)
    return regulation
