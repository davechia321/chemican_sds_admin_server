from datetime import datetime, timezone
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanySamlConnection, User
from app.schemas.company_saml_connection import (
    CompanySAMLConnectionCreate,
    CompanySAMLConnectionUpdate,
)


class CRUDCompanySamlConnection(CRUDBase[CompanySamlConnection, None, None]):
    def check_domain_conflicts(
        self,
        db: Session,
        *,
        company_id: str,
        domains: List[str],
        auto_provisioning_enabled: bool
    ) -> Optional[List[str]]:
        """
        Check if any domains conflict with other companies' SAML settings.
        Conflict occurs when:
        - Either the new setting OR existing setting has JIT Provisioning enabled
        - Both share the same domain(s)

        Returns list of conflicting domains if found, None otherwise.
        """
        # Find other companies with overlapping domains
        conflicts = (
            db.query(CompanySamlConnection)
            .filter(
                CompanySamlConnection.company_id != company_id,
                CompanySamlConnection.domains.overlap(domains)
            )
            .all()
        )

        if not conflicts:
            return None

        # Collect conflicting domains where at least one side has JIT enabled
        conflicting_domains = []
        for conflict in conflicts:
            # Conflict only if either side has JIT Provisioning enabled
            if auto_provisioning_enabled or conflict.auto_provisioning_enabled:
                for domain in domains:
                    if domain in conflict.domains:
                        conflicting_domains.append(domain)

        if not conflicting_domains:
            return None

        return list(set(conflicting_domains))  # Remove duplicates

    def _raise_domain_conflict_error(self, conflicting_domains: List[str]) -> None:
        """Raise HTTPException for domain conflicts."""
        domains_str = ', '.join(conflicting_domains)
        raise HTTPException(
            status_code=409,
            detail=(
                f"以下のドメインは他のテナントで既に使用されています。"
                f"JIT Provisioningを有効にするには、"
                f"他のテナントがこのドメインを使用していない必要があります: "
                f"{domains_str}"
            )
        )

    def create(
        self, db: Session, *, obj_in: CompanySAMLConnectionCreate
    ) -> Optional[CompanySamlConnection]:
        # Check for domain conflicts
        conflicting_domains = self.check_domain_conflicts(
            db,
            company_id=obj_in.company_id,
            domains=obj_in.domains,
            auto_provisioning_enabled=obj_in.auto_provisioning_enabled,
        )

        if conflicting_domains:
            self._raise_domain_conflict_error(conflicting_domains)

        obj_in_data = CompanySamlConnection(
            company_id=obj_in.company_id,
            clerk_org_id=obj_in.clerk_org_id,
            domains=obj_in.domains,
            saml_type=obj_in.saml_type,
            auto_provisioning_enabled=obj_in.auto_provisioning_enabled,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )
        db.add(obj_in_data)
        (
            db.query(User)
            .filter(
                User.company_id == obj_in.company_id,
                User.is_active.is_(False),
                User.deleted_at.is_(None)
            )
            .update(
                {
                    User.is_active: True
                },
            )
        )
        db.flush()

        return obj_in_data

    def update(
        self,
        db: Session,
        db_obj: CompanySamlConnection,
        obj_in: CompanySAMLConnectionUpdate,
    ):
        # Check for domain conflicts if updating domains or auto_provisioning_enabled
        update_dict = obj_in.dict(exclude_unset=True)

        # Get the values that will be used for conflict check
        domains = update_dict.get('domains', db_obj.domains)
        auto_provisioning = update_dict.get(
            'auto_provisioning_enabled',
            db_obj.auto_provisioning_enabled
        )

        # Check for conflicts
        conflicting_domains = self.check_domain_conflicts(
            db,
            company_id=db_obj.company_id,
            domains=domains,
            auto_provisioning_enabled=auto_provisioning,
        )

        if conflicting_domains:
            self._raise_domain_conflict_error(conflicting_domains)

        for field, value in update_dict.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.flush()
        return db_obj

    def remove(self, db: Session, id: int):
        obj = db.query(CompanySamlConnection).get(id)
        if obj:
            db.delete(obj)
            db.flush()
        return obj

    def get_by_company_id(
        self, db: Session, *, company_id: str
    ) -> Optional[CompanySamlConnection]:
        return (
            db.query(CompanySamlConnection)
            .filter(CompanySamlConnection.company_id == company_id)
            .first()
        )


company_saml_connection = CRUDCompanySamlConnection(CompanySamlConnection)
