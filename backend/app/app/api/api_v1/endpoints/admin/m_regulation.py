from typing import Any, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404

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
    # Use optimized bulk query to avoid N+1 problem
    items = crud.m_regulation.get_multi_with_db_regulation_ids(
        db, regulations=regulations
    )
    return {"total": total, "items": items}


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
    regulation = get_object_or_404(
        crud.m_regulation.get_by_id,
        db,
        id,
        "Regulation not found"
    )
    return crud.m_regulation.get_with_db_regulation_ids(db, regulation=regulation)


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
    # Validate law_id exists if it's not 0 (0 means not assigned)
    if regulation_in.law_id > 0:
        if not crud.m_law.get_by_id(db, id=regulation_in.law_id):
            raise HTTPException(
                status_code=400,
                detail=f"law_id {regulation_in.law_id} は存在しません"
            )

    try:
        regulation = crud.m_regulation.create(db, obj_in=regulation_in)
        return crud.m_regulation.get_with_db_regulation_ids(db, regulation=regulation)
    except Exception:
        db.rollback()
        raise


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

    # Validate law_id exists if provided and not 0 (0 means not assigned)
    if regulation_in.law_id is not None and regulation_in.law_id > 0:
        if not crud.m_law.get_by_id(db, id=regulation_in.law_id):
            raise HTTPException(
                status_code=400,
                detail=f"law_id {regulation_in.law_id} は存在しません"
            )

    try:
        if regulation_in.db_regulation_ids is not None:
            crud.m_regulation.update_db_regulation_mappings(
                db,
                m_regulation_id=id,
                db_regulation_ids=regulation_in.db_regulation_ids
            )

        regulation = crud.m_regulation.update(
            db, db_obj=regulation, obj_in=regulation_in
        )
        return crud.m_regulation.get_with_db_regulation_ids(
            db, regulation=regulation
        )
    except Exception:
        db.rollback()
        raise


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

    referenced_count = crud.m_regulation.get_sds_reference_count(db, id=id)
    if referenced_count > 0:
        raise HTTPException(
            status_code=400,
            detail=f"この規制は{referenced_count}件のSDSレコードに参照されているため削除できません。先に参照を削除してください。"
        )

    result = crud.m_regulation.get_with_db_regulation_ids(db, regulation=regulation)
    crud.m_regulation.remove(db, id=id)
    return result
