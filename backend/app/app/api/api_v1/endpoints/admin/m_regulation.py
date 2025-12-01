from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from app.models.m_regulation import MRegulation

router = APIRouter()


def _build_response(
    regulation: MRegulation, db_regulation_ids: List[int]
) -> Dict[str, Any]:
    """Build response dict for a m_regulation with db_regulation_ids."""
    return {
        "id": regulation.id,
        "name": regulation.name,
        "name_ja": regulation.name_ja,
        "name_en": regulation.name_en,
        "law_id": regulation.law_id,
        "created_at": regulation.created_at,
        "updated_at": regulation.updated_at,
        "db_regulation_ids": db_regulation_ids,
    }


def _build_multi_response(
    db: Session, regulations: List[MRegulation]
) -> List[Dict[str, Any]]:
    """Build response list for multiple m_regulations."""
    if not regulations:
        return []

    ids = [r.id for r in regulations]
    mappings = crud.m_regulation.get_db_regulation_mappings(db, ids=ids)

    # Build mapping dict
    id_to_db_reg_ids: Dict[int, List[int]] = {id_: [] for id_ in ids}
    for m in mappings:
        id_to_db_reg_ids[m.m_regulation_id].append(m.db_regulation_id)

    return [
        _build_response(reg, id_to_db_reg_ids.get(reg.id, []))
        for reg in regulations
    ]


@router.get(
    "",
    response_model=schemas.MRegulationsWithTotal,
)
def get_regulations(
    db: Session = Depends(deps.get_db),
    page: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1),
    q: Optional[str] = None,
    law_id: Optional[int] = None,
    law_ids: Optional[List[int]] = Query(None),
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve regulations list.

    Args:
        page: Page number (0-indexed)
        limit: Maximum number of records to return per page
        q: Search query (searches in name, name_ja, name_en)
        law_id: Filter by single law ID
        law_ids: Filter by multiple law IDs

    Returns:
        Total count and list of regulations
    """
    skip = page * limit

    # Build law_id_list from law_id and law_ids
    law_id_list = []
    if law_ids:
        law_id_list = law_ids
    elif law_id is not None:
        law_id_list = [law_id]

    regulations = crud.m_regulation.get_multi(
        db,
        skip=skip,
        limit=limit,
        search=q,
        law_id_list=law_id_list,
    )
    total = crud.m_regulation.count(db, search=q, law_id_list=law_id_list)
    items = _build_multi_response(db, regulations)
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
    mappings = crud.m_regulation.get_db_regulation_mappings(
        db, ids=[regulation.id]
    )
    db_regulation_ids = [m.db_regulation_id for m in mappings]
    return _build_response(regulation, db_regulation_ids)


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
        db.commit()
        return _build_response(regulation, [])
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

    # Validate db_regulation_ids exist if provided
    if regulation_in.db_regulation_ids is not None:
        for db_reg_id in regulation_in.db_regulation_ids:
            if not crud.db_regulation.get_by_id(db, id=db_reg_id):
                raise HTTPException(
                    status_code=400,
                    detail=f"db_regulation_id {db_reg_id} は存在しません"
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
        db.commit()
        mappings = crud.m_regulation.get_db_regulation_mappings(
            db, ids=[regulation.id]
        )
        db_regulation_ids = [m.db_regulation_id for m in mappings]
        return _build_response(regulation, db_regulation_ids)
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
            detail=f"この規制は{referenced_count}件のSDSレコードに"
                   f"参照されているため削除できません。先に参照を削除してください。"
        )

    mappings = crud.m_regulation.get_db_regulation_mappings(
        db, ids=[regulation.id]
    )
    db_regulation_ids = [m.db_regulation_id for m in mappings]
    result = _build_response(regulation, db_regulation_ids)

    try:
        crud.m_regulation.remove(db, id=id)
        db.commit()
        return result
    except Exception:
        db.rollback()
        raise
