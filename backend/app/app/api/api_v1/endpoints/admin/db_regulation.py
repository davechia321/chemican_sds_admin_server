from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from app.models.db_regulation import DbRegulation

router = APIRouter()


def _get_m_regulation_ids_map(
    db: Session, db_regulation_ids: List[int]
) -> Dict[int, List[int]]:
    """Get m_regulation_ids mapping for multiple db_regulations."""
    if not db_regulation_ids:
        return {}

    mappings = crud.db_regulation.get_m_regulation_mappings(db, ids=db_regulation_ids)
    id_to_m_reg_ids: Dict[int, List[int]] = {id_: [] for id_ in db_regulation_ids}
    for m in mappings:
        id_to_m_reg_ids[m.db_regulation_id].append(m.m_regulation_id)
    return id_to_m_reg_ids


@router.get(
    "",
    response_model=schemas.DbRegulationsWithTotal,
)
def get_db_regulations(
    db: Session = Depends(deps.get_db),
    page: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1),
    q: Optional[str] = None,
    law_id: Optional[int] = None,
    law_ids: Optional[List[int]] = Query(None),
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve db_regulations list.

    Args:
        page: Page number (0-indexed)
        limit: Maximum number of records to return per page
        q: Search query (searches in name_ja, name_en)
        law_id: Filter by single law ID
        law_ids: Filter by multiple law IDs

    Returns:
        Total count and list of db_regulations
    """
    skip = page * limit

    # Build law_id_list from law_id and law_ids
    law_id_list = []
    if law_ids:
        law_id_list = law_ids
    elif law_id is not None:
        law_id_list = [law_id]

    regulations = crud.db_regulation.get_multi(
        db,
        skip=skip,
        limit=limit,
        search=q,
        law_id_list=law_id_list,
    )
    total = crud.db_regulation.count(db, search=q, law_id_list=law_id_list)

    # Get m_regulation_ids for all regulations
    ids = [r.id for r in regulations]
    id_to_m_reg_ids = _get_m_regulation_ids_map(db, ids)

    items = [
        schemas.DbRegulation(
            id=reg.id,
            name_ja=reg.name_ja,
            name_en=reg.name_en,
            law_id=reg.law_id,
            created_at=reg.created_at,
            updated_at=reg.updated_at,
            m_regulation_ids=id_to_m_reg_ids.get(reg.id, [])
        )
        for reg in regulations
    ]
    return schemas.DbRegulationsWithTotal(total=total, items=items)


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
    mappings = crud.db_regulation.get_m_regulation_mappings(
        db, ids=[regulation.id]
    )
    m_regulation_ids = [m.m_regulation_id for m in mappings]
    return schemas.DbRegulation(
        id=regulation.id,
        name_ja=regulation.name_ja,
        name_en=regulation.name_en,
        law_id=regulation.law_id,
        created_at=regulation.created_at,
        updated_at=regulation.updated_at,
        m_regulation_ids=m_regulation_ids
    )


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
        db.commit()
        return schemas.DbRegulation(
            id=regulation.id,
            name_ja=regulation.name_ja,
            name_en=regulation.name_en,
            law_id=regulation.law_id,
            created_at=regulation.created_at,
            updated_at=regulation.updated_at,
            m_regulation_ids=[]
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

    # Validate m_regulation_ids exist if provided
    if regulation_in.m_regulation_ids is not None:
        for m_reg_id in regulation_in.m_regulation_ids:
            if not crud.m_regulation.get_by_id(db, id=m_reg_id):
                raise HTTPException(
                    status_code=400,
                    detail=f"m_regulation_id {m_reg_id} は存在しません"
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
        db.commit()
        mappings = crud.db_regulation.get_m_regulation_mappings(
            db, ids=[regulation.id]
        )
        m_regulation_ids = [m.m_regulation_id for m in mappings]
        return schemas.DbRegulation(
            id=regulation.id,
            name_ja=regulation.name_ja,
            name_en=regulation.name_en,
            law_id=regulation.law_id,
            created_at=regulation.created_at,
            updated_at=regulation.updated_at,
            m_regulation_ids=m_regulation_ids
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

    mappings = crud.db_regulation.get_m_regulation_mappings(
        db, ids=[regulation.id]
    )
    m_regulation_ids = [m.m_regulation_id for m in mappings]
    result = schemas.DbRegulation(
        id=regulation.id,
        name_ja=regulation.name_ja,
        name_en=regulation.name_en,
        law_id=regulation.law_id,
        created_at=regulation.created_at,
        updated_at=regulation.updated_at,
        m_regulation_ids=m_regulation_ids
    )

    try:
        crud.db_regulation.remove(db, id=id)
        db.commit()
        return result
    except Exception:
        db.rollback()
        raise
