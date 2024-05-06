import datetime
from sqlalchemy import and_
from typing import Any, Dict, List, Optional
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.sds_tag import SdsTag
from app.schemas.sds_tag import SdsTagCreate, SdsTagUpdate

class CRUDAssistantSdsTag(CRUDBase[SdsTag, SdsTagCreate, SdsTagUpdate]):

    def create_bulk(self, db: Session, *, list_obj_in: list[SdsTagCreate]) -> list[SdsTag]:
        list_obj_in = [
          SdsTag(
            company_id=obj_in.company_id,
            sds_id=obj_in.sds_id,
            tag_id=obj_in.tag_id,
          )
          for obj_in in list_obj_in
        ]

        db.add_all(list_obj_in)
        db.flush()

        return list_obj_in

    def get_tags(self, db: Session, *, company_id: str, sds_id: str) -> list[SdsTag]:  # Proper indentation
        return db.query(SdsTag).filter(
          and_(
            SdsTag.company_id == company_id,
            SdsTag.sds_id == sds_id
          )
        ).with_entities(SdsTag.id, SdsTag.company_id, SdsTag.sds_id, SdsTag.tag_id).all()

    def get_tags_id(self, db:Session, *, company_id: str, sds_id: str, tag_id: list[int]) -> list[SdsTag]:
        return db.query(SdsTag).filter(
          and_(
            SdsTag.company_id == company_id,
            SdsTag.sds_id == sds_id,
            SdsTag.tag_id.in_(tag_id),
          )
        ).with_entities(SdsTag.id, SdsTag.company_id, SdsTag.sds_id, SdsTag.tag_id).all()

    def update_tags(self, db: Session, *, company_id: str, sds_id: str, obj_in: List[SdsTag]) -> list[SdsTag]:
      db.query(SdsTag).filter(SdsTag.company_id == company_id, SdsTag.sds_id == sds_id).delete()

      db.flush()
      return self.create_bulk(db=db, list_obj_in=obj_in)

    def delete_tags_id(self, db: Session, *, tag_id: int):
        db.query(SdsTag).filter(SdsTag.tag_id == tag_id).delete()
        db.commit()

    def delete_by_company_id(self, db: Session, company_id: str):
        db.query(SdsTag).filter(SdsTag.company_id == company_id).delete()
        db.flush()


sdsTag = CRUDAssistantSdsTag(SdsTag)
