from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, HTTPException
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


@router.post("", response_model=schemas.MLaw)
def create_law(
    *,
    db: Session = Depends(deps.get_db),
    law_in: schemas.MLawCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new law.

    Args:
        law_in: Law data

    Returns:
        Created law object
    """
    law = crud.m_law.create(db, obj_in=law_in)
    return law


@router.put("/{id}", response_model=schemas.MLaw)
def update_law(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    law_in: schemas.MLawUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update law.

    Args:
        id: Law ID
        law_in: Law update data

    Returns:
        Updated law object
    """
    law = crud.m_law.get_by_id(db, id=id)
    if not law:
        raise HTTPException(status_code=404, detail="Law not found")
    law = crud.m_law.update(db, db_obj=law, obj_in=law_in)
    return law


@router.delete("/{id}", response_model=schemas.MLaw)
def delete_law(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete law.

    Args:
        id: Law ID

    Returns:
        Deleted law object
    """
    law = crud.m_law.get_by_id(db, id=id)
    if not law:
        raise HTTPException(status_code=404, detail="Law not found")

    # Check if law is referenced by any regulations
    regulations_count = crud.m_regulation.count(db, law_id_list=[id])
    if regulations_count > 0:
        raise HTTPException(
            status_code=400,
            detail=f"この法令は{regulations_count}件の規制に参照されているため削除できません。先に規制を削除してください。"
        )

    law = crud.m_law.remove(db, id=id)
    return law
