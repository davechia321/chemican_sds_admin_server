from typing import Any, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404

router = APIRouter()


@router.get(
    "",
    response_model=schemas.DbRegulationsWithTotal,
)
def get_db_regulations(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    q: Optional[str] = None,
    law_id: Optional[int] = None,
    law_ids: Optional[List[int]] = Query(None),
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve db_regulations list.

    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        q: Search query (searches in name_ja, name_en)
        law_id: Filter by single law ID
        law_ids: Filter by multiple law IDs

    Returns:
        Total count and list of db_regulations
    """
    regulations = crud.db_regulation.get_multi(
        db,
        skip=skip,
        limit=limit,
        search=q,
        law_id=law_id,
        law_ids=law_ids,
    )
    total = crud.db_regulation.count(db, search=q, law_id=law_id, law_ids=law_ids)
    # Use optimized bulk query to avoid N+1 problem
    items = crud.db_regulation.get_multi_with_m_regulation_ids(
        db, regulations=regulations
    )
    return {"total": total, "items": items}


@router.get("/{id}", response_model=schemas.DbRegulation)
def get_db_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get db_regulation by ID.

    Args:
        id: DbRegulation ID

    Returns:
        DbRegulation object
    """
    regulation = get_object_or_404(
        crud.db_regulation.get_by_id,
        db,
        id,
        "DbRegulation not found"
    )
    return crud.db_regulation.get_with_m_regulation_ids(db, regulation=regulation)


@router.post("", response_model=schemas.DbRegulation)
def create_db_regulation(
    *,
    db: Session = Depends(deps.get_db),
    regulation_in: schemas.DbRegulationCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new db_regulation.

    Args:
        regulation_in: DbRegulation data

    Returns:
        Created db_regulation object
    """
    existing = crud.db_regulation.get_by_id(db, id=regulation_in.id)
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"ID {regulation_in.id} は既に存在します"
        )

    # Validate law_id exists
    if not crud.m_law.get_by_id(db, id=regulation_in.law_id):
        raise HTTPException(
            status_code=400,
            detail=f"law_id {regulation_in.law_id} は存在しません"
        )

    try:
        regulation = crud.db_regulation.create(db, obj_in=regulation_in)
        return crud.db_regulation.get_with_m_regulation_ids(
            db, regulation=regulation
        )
    except Exception:
        db.rollback()
        raise


@router.put("/{id}", response_model=schemas.DbRegulation)
def update_db_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    regulation_in: schemas.DbRegulationUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update db_regulation.

    Args:
        id: DbRegulation ID
        regulation_in: DbRegulation update data

    Returns:
        Updated db_regulation object
    """
    regulation = crud.db_regulation.get_by_id(db, id=id)
    if not regulation:
        raise HTTPException(status_code=404, detail="DbRegulation not found")

    # Validate law_id exists if provided
    if regulation_in.law_id is not None:
        if not crud.m_law.get_by_id(db, id=regulation_in.law_id):
            raise HTTPException(
                status_code=400,
                detail=f"law_id {regulation_in.law_id} は存在しません"
            )

    try:
        if regulation_in.m_regulation_ids is not None:
            crud.db_regulation.update_m_regulation_mappings(
                db,
                db_regulation_id=id,
                m_regulation_ids=regulation_in.m_regulation_ids
            )

        regulation = crud.db_regulation.update(
            db, db_obj=regulation, obj_in=regulation_in
        )
        return crud.db_regulation.get_with_m_regulation_ids(
            db, regulation=regulation
        )
    except Exception:
        db.rollback()
        raise


@router.delete("/{id}", response_model=schemas.DbRegulation)
def delete_db_regulation(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete db_regulation.

    Args:
        id: DbRegulation ID

    Returns:
        Deleted db_regulation object
    """
    regulation = crud.db_regulation.get_by_id(db, id=id)
    if not regulation:
        raise HTTPException(status_code=404, detail="DbRegulation not found")

    result = crud.db_regulation.get_with_m_regulation_ids(db, regulation=regulation)

    try:
        crud.db_regulation.remove(db, id=id)
        return result
    except Exception:
        db.rollback()
        raise
