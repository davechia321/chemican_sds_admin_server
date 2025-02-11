from sqlalchemy.orm import Session

from app.constant.enum import UsedTokenType
from app.crud.base import CRUDBase
from app.models import UsedUserToken
from app.schemas.used_user_token import UsedUserTokenCreate


class CRUDUsedUserToken(CRUDBase[UsedUserToken, UsedUserTokenCreate, None]):
    def create(self, db: Session, *, obj_in: UsedUserTokenCreate) -> UsedUserToken:
        db_obj = UsedUserToken(
            id=obj_in.id,
            user_id=obj_in.user_id,
            company_id=obj_in.company_id,
            type=obj_in.type,
            expired_at=obj_in.expired_at,
        )
        db.add(db_obj)
        db.flush()

        return db_obj


    def delete_activation_token_by_user_id(self, db: Session, *, user_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.user_id == user_id)
         .filter(UsedUserToken.type == UsedTokenType.ACTIVATION.value)
         .delete())
        db.flush()


    def delete_access_token_by_company_id(self, db: Session, *, company_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.company_id == company_id)
         .filter(UsedUserToken.type == UsedTokenType.ACCESS_TOKEN.value)
         .delete())
        db.flush()


used_user_token = CRUDUsedUserToken(UsedUserToken)
