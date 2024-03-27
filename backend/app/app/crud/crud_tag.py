import datetime
from sqlalchemy import and_
from fastapi import HTTPException
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagUpdate

class CRUDTag(CRUDBase[Tag, TagCreate, TagUpdate]):
    def get_by_name_company_id_not_delete(self, db: Session, *, name: str, company_id: str) -> Optional[Tag]:
        return db.query(Tag).filter(Tag.name == name).filter(Tag.company_id == company_id).filter(Tag.deleted_at.is_(None)).first()

    def get_by_name(self, db: Session, *, name: str, company_id: str) -> Optional[Tag]:
        return db.query(Tag).filter(Tag.name == name).filter(Tag.company_id == company_id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Tag]:
        return db.query(Tag).offset(skip).limit(limit).all()

    def get_company_tags(self, db: Session, *, company_id: str) -> List[Tag]:
        return (
            db.query(Tag)
            .filter(Tag.company_id == company_id)
            .filter(Tag.deleted_at.is_(None))
            .all()
        )

    def is_company_tag(self, db: Session, *, tag_id: int, company_id: str) -> bool:
        return db.query(Tag).filter(
            and_(
                Tag.id == tag_id,
                Tag.company_id == company_id,
                Tag.deleted_at.is_(None)
            )
        ).first() is not None

    def get_by_id(self, db: Session, *, id: int) -> Optional[Tag]:
        return db.query(Tag).filter(Tag.id == id).filter(Tag.deleted_at.is_(None)).first()

    def create(self, db: Session, *, obj_in: TagCreate) -> Tag:
        db_obj = Tag(
            company_id=obj_in.company_id,
            name=obj_in.name,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def update(self, db: Session, *, id: int, name: str) -> Tag:
        tag = db.query(Tag).filter(Tag.id == id).first()
        tag.name = name

        db.flush() 
        return tag

    def delete(self, db: Session, *, id: int) -> Tag:
        tag = db.query(Tag).filter(Tag.id == id).first()
        tag.deleted_at = datetime.datetime.now()
        
        db.flush()
        return tag

tag = CRUDTag(Tag)
