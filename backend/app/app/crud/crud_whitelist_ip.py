from typing import Optional, List

from sqlalchemy.orm import Session, joinedload

from app.crud.base import CRUDBase
from app.models.whitelist_ip import WhitelistIp
from app.schemas.whitelist_ip import WhitelistIpCreate, WhitelistIpUpdate


class CRUDWhitelistIp(CRUDBase[WhitelistIp, WhitelistIpCreate, WhitelistIpUpdate]):
    def get_all(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
    ) -> List[WhitelistIp]:
        return (
            db.query(WhitelistIp)
            .options(joinedload(WhitelistIp.company))
            .order_by(WhitelistIp.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def count(self, db: Session) -> int:
        return db.query(WhitelistIp).count()

    def get_multi_by_company_id(
        self, db: Session, *, company_id: str
    ) -> Optional[WhitelistIp]:
        return db.query(WhitelistIp).filter(WhitelistIp.company_id == company_id).all()

    def get_by_company_id_and_ip_address(
        self, db: Session, *, company_id: str, ip_address: str
    ) -> Optional[WhitelistIp]:
        return (
            db.query(WhitelistIp)
            .filter(WhitelistIp.company_id == company_id)
            .filter(WhitelistIp.ip_address == ip_address)
            .first()
        )

    def delete(self, db: Session, *, company_id: str, ip_address: str) -> WhitelistIp:
        whitelist_ip = self.get_by_company_id_and_ip_address(
            db, company_id=company_id, ip_address=ip_address
        )
        db.delete(whitelist_ip)

        db.commit()

        return whitelist_ip

    def delete_company_whitelist_ips(
        self, db: Session, *, company_id: str
    ) -> List[WhitelistIp]:
        whitelist_ips = self.get_multi_by_company_id(db, company_id=company_id)
        for whitelist_ip in whitelist_ips:
            db.delete(whitelist_ip)

        db.commit()

        return whitelist_ips


whitelist_ip = CRUDWhitelistIp(WhitelistIp)
