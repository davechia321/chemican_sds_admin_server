from typing import List

from app.crud.base import CRUDBase
from app.models.user_reanalysis_comment import UserReanalysisComment
from app.schemas.user_reanalysis_comment import (UserReanalysisCommentBase,
                                                 UserReanalysisCommentCreate,
                                                 UserReanalysisCommentInDB)
from sqlalchemy.orm import Session


class CRUDUserReanalysisComment(CRUDBase[UserReanalysisComment, UserReanalysisCommentBase, UserReanalysisCommentCreate]):
    def get_multi_by_sds_id(self, db: Session, *, sds_id: str) -> List[UserReanalysisCommentInDB]:
        return (
            db.query(UserReanalysisComment)
            .filter(UserReanalysisComment.sds_id == sds_id)
            .all()
        )

user_reanalysis_comment = CRUDUserReanalysisComment(UserReanalysisComment)
