from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_template import DynamicListTemplate
from app.models.dynamic_list_template_label import DynamicListTemplateLabel
from app.models.dynamic_list_template_related_link import DynamicListTemplateRelatedLink
from app.models.dynamic_list_template_category_association import DynamicListTemplateCategoryAssociation
from app.models.dynamic_list_template_law import DynamicListTemplateLaw
from app.models.dynamic_list_template_regulation import DynamicListTemplateRegulation
from app.models.dynamic_list_template_category import DynamicListCategory
from app.models.dynamic_list_label import DynamicListLabel
from app.schemas.dynamic_list_template import (
    DynamicListTemplateCreate,
    DynamicListTemplateUpdate,
)
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_


class CRUDDynamicListTemplate(
    CRUDBase[
        DynamicListTemplate, DynamicListTemplateCreate, DynamicListTemplateUpdate
    ]
):
    def _add_category_relationships(
        self, db: Session, template_id: int, category_ids: list[int]
    ) -> None:
        """Add category relationships for a template."""
        for category_id in category_ids:
            template_category = DynamicListTemplateCategoryAssociation(
                template_id=template_id, category_id=category_id
            )
            db.add(template_category)

    def _add_label_relationships(
        self, db: Session, template_id: int, label_ids: list[int]
    ) -> None:
        """Add label relationships for a template."""
        for label_id in label_ids:
            template_label = DynamicListTemplateLabel(
                template_id=template_id, label_id=label_id
            )
            db.add(template_label)

    def create(
        self, db: Session, *, obj_in: DynamicListTemplateCreate
    ) -> DynamicListTemplate:
        # Extract relationship IDs before creating template
        label_ids = obj_in.label_ids or []
        category_ids = obj_in.category_ids or []
        related_link_ids = obj_in.related_link_ids or []
        law_ids = obj_in.law_ids or []
        regulation_ids = obj_in.regulation_ids or []

        # Create template without relationship IDs
        obj_data = obj_in.model_dump(exclude={"label_ids", "category_ids", "related_link_ids", "law_ids", "regulation_ids"})
        db_obj = DynamicListTemplate(**obj_data)
        db.add(db_obj)
        db.flush()

        # Add category relationships
        if category_ids:
            self._add_category_relationships(db, db_obj.id, category_ids)
            db.flush()

        # Add label relationships
        if label_ids:
            self._add_label_relationships(db, db_obj.id, label_ids)
            db.flush()

        # Add law relationships
        if law_ids:
            self._add_law_relationships(db, db_obj.id, law_ids)
            db.flush()

        # Add regulation relationships
        if regulation_ids:
            self._add_regulation_relationships(db, db_obj.id, regulation_ids)
            db.flush()

        # Add related_link relationships
        if related_link_ids:
            for idx, related_link_id in enumerate(related_link_ids):
                template_related_link = DynamicListTemplateRelatedLink(
                    template_id=db_obj.id,
                    related_link_id=related_link_id,
                    display_order=idx
                )
                db.add(template_related_link)
            db.flush()

        db.refresh(db_obj)
        return db_obj

    def _remove_category_relationships(
        self, db: Session, template_id: int
    ) -> None:
        """Remove all category relationships for a template."""
        db.query(DynamicListTemplateCategoryAssociation).filter(
            DynamicListTemplateCategoryAssociation.template_id == template_id
        ).delete()

    def _remove_label_relationships(
        self, db: Session, template_id: int
    ) -> None:
        """Remove all label relationships for a template."""
        db.query(DynamicListTemplateLabel).filter(
            DynamicListTemplateLabel.template_id == template_id
        ).delete()

    def _add_law_relationships(
        self, db: Session, template_id: int, law_ids: list[int]
    ) -> None:
        """Add law relationships for a template."""
        for law_id in law_ids:
            template_law = DynamicListTemplateLaw(
                template_id=template_id, law_id=law_id
            )
            db.add(template_law)

    def _remove_law_relationships(
        self, db: Session, template_id: int
    ) -> None:
        """Remove all law relationships for a template."""
        db.query(DynamicListTemplateLaw).filter(
            DynamicListTemplateLaw.template_id == template_id
        ).delete()

    def _add_regulation_relationships(
        self, db: Session, template_id: int, regulation_ids: list[int]
    ) -> None:
        """Add regulation relationships for a template."""
        for regulation_id in regulation_ids:
            template_regulation = DynamicListTemplateRegulation(
                template_id=template_id, regulation_id=regulation_id
            )
            db.add(template_regulation)

    def _remove_regulation_relationships(
        self, db: Session, template_id: int
    ) -> None:
        """Remove all regulation relationships for a template."""
        db.query(DynamicListTemplateRegulation).filter(
            DynamicListTemplateRegulation.template_id == template_id
        ).delete()

    def update(
        self,
        db: Session,
        *,
        db_obj: DynamicListTemplate,
        obj_in: DynamicListTemplateUpdate,
    ) -> DynamicListTemplate:
        # Extract relationship IDs before updating
        label_ids = obj_in.label_ids
        category_ids = obj_in.category_ids
        related_link_ids = obj_in.related_link_ids
        law_ids = obj_in.law_ids
        regulation_ids = obj_in.regulation_ids

        # Update template fields
        obj_data = obj_in.model_dump(
            exclude={
                "label_ids",
                "category_ids",
                "related_link_ids",
                "law_ids",
                "regulation_ids",
            },
            exclude_unset=True,
        )
        for field, value in obj_data.items():
            setattr(db_obj, field, value)

        # Update category relationships if provided
        if category_ids is not None:
            self._remove_category_relationships(db, db_obj.id)
            db.flush()

            if category_ids:
                self._add_category_relationships(db, db_obj.id, category_ids)
                db.flush()

        # Update label relationships if provided
        if label_ids is not None:
            self._remove_label_relationships(db, db_obj.id)
            db.flush()

            if label_ids:
                self._add_label_relationships(db, db_obj.id, label_ids)
                db.flush()

        # Update law relationships if provided
        if law_ids is not None:
            self._remove_law_relationships(db, db_obj.id)
            db.flush()

            if law_ids:
                self._add_law_relationships(db, db_obj.id, law_ids)
                db.flush()

        # Update regulation relationships if provided
        if regulation_ids is not None:
            self._remove_regulation_relationships(db, db_obj.id)
            db.flush()

            if regulation_ids:
                self._add_regulation_relationships(
                    db, db_obj.id, regulation_ids
                )
                db.flush()

        # Update related_link relationships if provided
        if related_link_ids is not None:
            # Remove existing relationships
            db.query(DynamicListTemplateRelatedLink).filter(
                DynamicListTemplateRelatedLink.template_id == db_obj.id
            ).delete()
            db.flush()

            # Add new relationships
            for idx, related_link_id in enumerate(related_link_ids):
                template_related_link = DynamicListTemplateRelatedLink(
                    template_id=db_obj.id,
                    related_link_id=related_link_id,
                    display_order=idx
                )
                db.add(template_related_link)
            db.flush()

        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListTemplate]:
        return (
            db.query(DynamicListTemplate)
            .options(joinedload(DynamicListTemplate.categories))
            .options(joinedload(DynamicListTemplate.labels))
            .options(joinedload(DynamicListTemplate.related_link_objects))
            .options(joinedload(DynamicListTemplate.laws))
            .options(joinedload(DynamicListTemplate.regulations))
            .filter(DynamicListTemplate.id == id)
            .first()
        )

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        category_id: Optional[int] = None,
        template_type: Optional[str] = None,
        status: Optional[str] = None,
        country_code: Optional[str] = None,
        q: Optional[str] = None,
    ) -> list[DynamicListTemplate]:
        query = (
            db.query(DynamicListTemplate)
            .options(joinedload(DynamicListTemplate.categories))
            .options(joinedload(DynamicListTemplate.labels))
            .options(joinedload(DynamicListTemplate.related_link_objects))
            .options(joinedload(DynamicListTemplate.laws))
            .options(joinedload(DynamicListTemplate.regulations))
        )

        if category_id is not None:
            # Filter by category through junction table
            query = query.join(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).filter(DynamicListTemplateCategoryAssociation.category_id == category_id)

        if template_type is not None:
            query = query.filter(DynamicListTemplate.template_type == template_type)

        if status is not None:
            query = query.filter(DynamicListTemplate.status == status)

        if country_code:
            query = query.filter(DynamicListTemplate.country_code == country_code)

        if q:
            # Search in name, overview, category names, and label names
            search_term = f"%{q}%"
            query = query.outerjoin(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).outerjoin(
                DynamicListCategory,
                DynamicListTemplateCategoryAssociation.category_id == DynamicListCategory.id
            ).outerjoin(
                DynamicListTemplateLabel,
                DynamicListTemplate.id == DynamicListTemplateLabel.template_id
            ).outerjoin(
                DynamicListLabel,
                DynamicListTemplateLabel.label_id == DynamicListLabel.id
            ).filter(
                or_(
                    DynamicListTemplate.name_ja.ilike(search_term),
                    DynamicListTemplate.name_en.ilike(search_term),
                    DynamicListTemplate.overview_ja.ilike(search_term),
                    DynamicListTemplate.overview_en.ilike(search_term),
                    DynamicListCategory.name_ja.ilike(search_term),
                    DynamicListLabel.name_ja.ilike(search_term),
                )
            ).distinct()

        return query.order_by(DynamicListTemplate.display_order).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        category_id: Optional[int] = None,
        template_type: Optional[str] = None,
        status: Optional[str] = None,
        country_code: Optional[str] = None,
        q: Optional[str] = None,
    ) -> int:
        query = db.query(DynamicListTemplate)

        if category_id is not None:
            # Filter by category through junction table
            query = query.join(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).filter(DynamicListTemplateCategoryAssociation.category_id == category_id)

        if template_type is not None:
            query = query.filter(DynamicListTemplate.template_type == template_type)

        if status is not None:
            query = query.filter(DynamicListTemplate.status == status)

        if country_code:
            query = query.filter(DynamicListTemplate.country_code == country_code)

        if q:
            # Search in name, overview, category names, and label names
            search_term = f"%{q}%"
            query = query.outerjoin(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).outerjoin(
                DynamicListCategory,
                DynamicListTemplateCategoryAssociation.category_id == DynamicListCategory.id
            ).outerjoin(
                DynamicListTemplateLabel,
                DynamicListTemplate.id == DynamicListTemplateLabel.template_id
            ).outerjoin(
                DynamicListLabel,
                DynamicListTemplateLabel.label_id == DynamicListLabel.id
            ).filter(
                or_(
                    DynamicListTemplate.name_ja.ilike(search_term),
                    DynamicListTemplate.name_en.ilike(search_term),
                    DynamicListTemplate.overview_ja.ilike(search_term),
                    DynamicListTemplate.overview_en.ilike(search_term),
                    DynamicListCategory.name_ja.ilike(search_term),
                    DynamicListLabel.name_ja.ilike(search_term),
                )
            ).distinct()

        return query.count()

    def remove(self, db: Session, *, id: int) -> DynamicListTemplate:
        obj = db.query(DynamicListTemplate).filter(DynamicListTemplate.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj

    def check_duplicate_conditions(
        self,
        db: Session,
        *,
        country_code: str,
        law_ids: list[int],
        regulation_ids: list[int],
        dbt_types: list[str],
        exclude_id: Optional[int] = None,
    ) -> Optional[DynamicListTemplate]:
        """
        Check if a template with the same extraction conditions already exists.

        Args:
            country_code: Country code to check
            law_ids: List of law IDs to check
            regulation_ids: List of regulation IDs to check
            dbt_types: List of DBT types to check
            exclude_id: Template ID to exclude from the check (for updates)

        Returns:
            The duplicate template if found, None otherwise
        """
        # Sort arrays for consistent comparison
        sorted_law_ids = sorted(law_ids or [])
        sorted_regulation_ids = sorted(regulation_ids or [])
        sorted_dbt_types = sorted(dbt_types or [])

        # Skip duplicate check if all extraction conditions are empty
        # Templates without any extraction conditions are considered unique
        if not sorted_law_ids and not sorted_regulation_ids and not sorted_dbt_types:
            return None

        # Get all templates with the same country_code
        query = db.query(DynamicListTemplate).filter(
            DynamicListTemplate.country_code == country_code
        )

        # Exclude the current template if updating
        if exclude_id is not None:
            query = query.filter(DynamicListTemplate.id != exclude_id)

        templates = query.all()

        # Check each template for exact match of all conditions
        for template in templates:
            # Get law IDs for this template
            template_law_ids = sorted([law.id for law in template.laws])

            # Get regulation IDs for this template
            template_regulation_ids = sorted(
                [reg.id for reg in template.regulations]
            )

            # Get DBT types for this template
            template_dbt_types = sorted(template.dbt_types or [])

            # Check if all conditions match
            if (
                template_law_ids == sorted_law_ids
                and template_regulation_ids == sorted_regulation_ids
                and template_dbt_types == sorted_dbt_types
            ):
                return template

        return None


dynamic_list_template = CRUDDynamicListTemplate(DynamicListTemplate)
