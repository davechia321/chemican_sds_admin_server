import datetime
from typing import Any, Dict, List, Optional, Union

from app.core.security import get_password_hash, verify_password
from app.crud.base import CRUDBase
from app.models import Department, DepartmentUser
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserUpdatePassword
from fastapi.encoders import jsonable_encoder
from sqlalchemy import and_, desc
from sqlalchemy.orm import Session, joinedload, noload


class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def get_all(self, db: Session, *, skip: int = 0, limit: int = 15,) -> List[User]:
        return (
            db.query(User)
            .filter(User.deleted_at.is_(None))
            .options(joinedload(User.company))
            .order_by(User.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_all_by_company_id(self, db: Session, company_id: str) -> List[User]:
        return (
            db.query(User)
            .options(joinedload(User.blocked))
            .filter(User.company_id == company_id)
            .filter(User.deleted_at.is_(None))
            .all()
        )

    def get_inactive_users_of_exact_age(self, db: Session, days: int) -> List[User]:
        target_date = datetime.datetime.now() - datetime.timedelta(days=days)
        return (
            db.query(User)
            .filter(User.is_active == False)
            .filter(User.deleted_at.is_(None))
            .filter(User.created_at >= target_date, User.created_at < target_date + datetime.timedelta(days=1))
            .all()
        )

    def get_inactive_users_older_than(self, db: Session, days: int) -> List[User]:
        target_date = datetime.datetime.now() - datetime.timedelta(days=days)
        return (
            db.query(User)
            .filter(User.is_active == False)
            .filter(User.deleted_at.is_(None))
            .filter(User.created_at < target_date)
            .all()
        )

    def count(self, db: Session, keyword=str, company_id=str) -> int:
        query = db.query(User)
        query = query.filter(User.deleted_at.is_(None))

        if company_id:
            query = query.filter(User.company_id == company_id)

        if keyword:
            keyword = f"%{keyword}%".lower()  # Prepare the keyword to use in ilike
            query = query.filter(
                User.email.ilike(keyword) |
                User.first_name.ilike(keyword) |
                User.middle_name.ilike(keyword) |
                User.last_name.ilike(keyword)
            )

        query = query.options(joinedload(User.company))
        return query.count()

    def get_by_email(self, db: Session, *, email: str) -> Optional[User]:
        return (
            db.query(User)
            .filter(User.email == email)
            .filter(User.deleted_at.is_(None))
            .first()
        )

    def get_by_uuid(self, db: Session, *, uuid: str) -> Optional[User]:
        return (
            db.query(User)
            .options(joinedload(User.role).joinedload("permissions"))
            .filter(User.uuid == uuid)
            .filter(User.deleted_at.is_(None))
            .first()
        )

    def get_by_uuid_and_company_id(self, db: Session, *, uuid: str, company_id: str) -> Optional[User]:
        return (
            db.query(User)
            .filter(User.uuid == uuid)
            .filter(User.company_id == company_id)
            .filter(User.deleted_at.is_(None))
            .first()
        )

    def get_active_user_by_department_id(self, db: Session, *, company_id: str, department_id: str) -> List[User]:
        return (
            db.query(User)
            # デフォルトの joinedload を無効化
            .options(noload(User.departments))
            .join(DepartmentUser, and_(DepartmentUser.department_id == department_id, User.uuid == DepartmentUser.user_id))
            .join(Department, Department.uuid == DepartmentUser.department_id)
            .filter(User.company_id == company_id)
            .filter(User.deleted_at.is_(None))
            .all()
        )

    def get_users_by_email_name_company(self, db: Session, keyword: str, company_id: str, limit: int, skip: int) -> List[User]:
        query = db.query(User)
        query = query.filter(User.deleted_at.is_(None))

        if company_id:
            query = query.filter(User.company_id == company_id)

        if keyword:
            keyword = f"%{keyword}%".lower()  # Prepare the keyword to use in ilike
            query = query.filter(
                User.email.ilike(keyword) |
                User.first_name.ilike(keyword) |
                User.middle_name.ilike(keyword) |
                User.last_name.ilike(keyword)
            )

        skip = max(0, skip)
        query = query.options(joinedload(User.company))
        # for user sort implementation
        query = query.order_by(desc(User.created_at))
        results = query.limit(limit).offset(skip).all()
        return results

    def create(self, db: Session, *, obj_in: UserCreate) -> User:
        db_obj = User(
            uuid=obj_in.uuid,
            email=obj_in.email,
            hashed_password=get_password_hash(obj_in.password),
            first_name=obj_in.first_name,
            last_name=obj_in.last_name,
            middle_name=obj_in.middle_name,
            company_id=obj_in.company_id,
            deleted_at=obj_in.deleted_at,
            role_id=obj_in.role_id,
            position=obj_in.position,
            phone=obj_in.phone,
            is_active=obj_in.is_active,
            locale=obj_in.locale,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def create_with_company(
        self, db: Session, *, obj_in: UserCreate, company_id: str
    ) -> User:
        obj_in_data = jsonable_encoder(obj_in)
        db_obj = self.model(**obj_in_data, company_id=company_id)
        db.add(db_obj)
        db.flush()

        return db_obj

    def update(
        self, db: Session, *, db_obj: User, obj_in: Union[UserUpdate, Dict[str, Any]],
    ) -> User:
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        if update_data.get("password"):
            hashed_password = get_password_hash(update_data["password"])
            del update_data["password"]
            update_data["hashed_password"] = hashed_password
        return super().update(db, db_obj=db_obj, obj_in=update_data)


    def bulk_update_role_by_company_id(self, db: Session, *, company_id: str, role_id: int):
        (db.query(User)
         .filter(User.company_id == company_id)
         .filter(User.deleted_at.is_(None))
         .update({User.role_id: role_id}, synchronize_session="fetch"))
        db.flush()


    def bulk_update_reset_tfa_phone_number_by_company_id(self, db: Session, *, company_id: str):
        (db.query(User)
         .filter(User.company_id == company_id)
         .filter(User.deleted_at.is_(None))
         .update({User.tfa_phone_number: None}, synchronize_session="fetch"))
        db.flush()


    def update_password(
        self, db: Session, *, db_obj: User, obj_in: UserUpdatePassword,
    ) -> User:
        user = db.query(User).filter(User.uuid == db_obj.uuid).first()

        user.hashed_password = get_password_hash(obj_in.password)
        db.flush()

        return user

    def update_role(self, db: Session, *, db_obj: User, role_id: int) -> User:
        user = db.query(User).filter(User.uuid == db_obj.uuid).first()

        user.role_id = role_id
        db.flush()

        return user

    def update_company_id(self, db: Session, user_uuid: str, company_id: str):
        user = (
            db.query(User)
            .filter(User.uuid == user_uuid)
            .filter(User.deleted_at.is_(None))
            .first()
        )
        user.company_id = company_id
        db.flush()

    def delete(self, db: Session, *, email: str) -> User:
        user = (
            db.query(User)
            .filter(and_(User.email == email, User.deleted_at.is_(None),))
            .one()
        )
        user.deleted_at = datetime.datetime.now()
        user.is_active = False

        db.flush()

        return user

    def delete_company_users(
        self,
        db: Session,
        *,
        company_id: str,
        deleted_at: datetime.datetime = datetime.datetime.now(),
    ) -> List[User]:
        users = db.query(User).filter(User.company_id == company_id).all()
        for user in users:
            user.deleted_at = deleted_at
            user.is_active = False

        db.flush()

        return users

    def authenticate(self, db: Session, *, email: str, password: str) -> Optional[User]:
        user = self.get_by_email(db, email=email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def change_company(self, db: Session, from_company_uuid: str, to_company_uuid: str):
        users = (
            db.query(User)
            .filter(User.company_id == from_company_uuid)
            .filter(User.deleted_at.is_(None))
            .all()
        )
        if users is None or len(users) == 0:
            return
        for user in users:
            user.company_id = to_company_uuid
        db.flush()


user = CRUDUser(User)
