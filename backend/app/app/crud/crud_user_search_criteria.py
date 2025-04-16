from datetime import datetime

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.user_search_criteria import UserSearchCriteria


class CRUDUserSearchCriteria(CRUDBase[UserSearchCriteria, None, None]):

    def delete_by_company_id(self, db: Session, *, company_id: str) -> None:
        criteria_list = (db.query(UserSearchCriteria)
                         .filter(UserSearchCriteria.company_id == company_id)
                         .filter(UserSearchCriteria.deleted_at.is_(None))
                         .all())
        for item in criteria_list:
            item.deleted_at = datetime.now()
        db.flush()


user_search_criteria = CRUDUserSearchCriteria(UserSearchCriteria)
