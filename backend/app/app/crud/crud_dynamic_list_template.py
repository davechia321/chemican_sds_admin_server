from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_template import DynamicListTemplate
from app.models.dynamic_list_template_label import DynamicListTemplateLabel
from app.models.dynamic_list_template_related_link import DynamicListTemplateRelatedLink
from app.models.dynamic_list_template_category_association import DynamicListTemplateCategoryAssociation
from app.schemas.dynamic_list_template import (
    DynamicListTemplateCreate,
    DynamicListTemplateUpdate,
)
from sqlalchemy.orm import Session, joinedload


class CRUDDynamicListTemplate(
    CRUDBase[
        DynamicListTemplate, DynamicListTemplateCreate, DynamicListTemplateUpdate
    ]
):
    def create(
        self, db: Session, *, obj_in: DynamicListTemplateCreate
    ) -> DynamicListTemplate:
        # Extract label_ids, category_ids, and related_link_ids before creating template
        label_ids = obj_in.label_ids if hasattr(obj_in, "label_ids") else []
        category_ids = obj_in.category_ids if hasattr(obj_in, "category_ids") else []
        related_link_ids = obj_in.related_link_ids if hasattr(obj_in, "related_link_ids") else []

        # Create template without label_ids, category_ids, and related_link_ids
        obj_data = obj_in.dict(exclude={"label_ids", "category_ids", "related_link_ids"})
        db_obj = DynamicListTemplate(**obj_data)
        db.add(db_obj)
        db.flush()

        # Add category relationships
        if category_ids:
            for category_id in category_ids:
                template_category = DynamicListTemplateCategoryAssociation(
                    template_id=db_obj.id, category_id=category_id
                )
                db.add(template_category)
            db.flush()

        # Add label relationships
        if label_ids:
            for label_id in label_ids:
                template_label = DynamicListTemplateLabel(
                    template_id=db_obj.id, label_id=label_id
                )
                db.add(template_label)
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

    def update(
        self,
        db: Session,
        *,
        db_obj: DynamicListTemplate,
        obj_in: DynamicListTemplateUpdate,
    ) -> DynamicListTemplate:
        # Extract label_ids, category_ids, and related_link_ids before updating
        label_ids = obj_in.label_ids if hasattr(obj_in, "label_ids") else None
        category_ids = obj_in.category_ids if hasattr(obj_in, "category_ids") else None
        related_link_ids = obj_in.related_link_ids if hasattr(obj_in, "related_link_ids") else None

        # Update template fields
        obj_data = obj_in.dict(exclude={"label_ids", "category_ids", "related_link_ids"}, exclude_unset=True)
        for field, value in obj_data.items():
            setattr(db_obj, field, value)

        # Update category relationships if provided
        if category_ids is not None:
            # Remove existing relationships
            db.query(DynamicListTemplateCategoryAssociation).filter(
                DynamicListTemplateCategoryAssociation.template_id == db_obj.id
            ).delete()
            db.flush()

            # Add new relationships
            for category_id in category_ids:
                template_category = DynamicListTemplateCategoryAssociation(
                    template_id=db_obj.id, category_id=category_id
                )
                db.add(template_category)
            db.flush()

        # Update label relationships if provided
        if label_ids is not None:
            # Remove existing relationships
            db.query(DynamicListTemplateLabel).filter(
                DynamicListTemplateLabel.template_id == db_obj.id
            ).delete()
            db.flush()

            # Add new relationships
            for label_id in label_ids:
                template_label = DynamicListTemplateLabel(
                    template_id=db_obj.id, label_id=label_id
                )
                db.add(template_label)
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
        is_free: Optional[bool] = None,
        country_code: Optional[str] = None,
    ) -> list[DynamicListTemplate]:
        query = (
            db.query(DynamicListTemplate)
            .options(joinedload(DynamicListTemplate.categories))
            .options(joinedload(DynamicListTemplate.labels))
            .options(joinedload(DynamicListTemplate.related_link_objects))
        )

        if category_id is not None:
            # Filter by category through junction table
            query = query.join(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).filter(DynamicListTemplateCategoryAssociation.category_id == category_id)

        if is_free is not None:
            query = query.filter(DynamicListTemplate.is_free == is_free)

        if country_code:
            query = query.filter(DynamicListTemplate.country_code == country_code)

        return query.order_by(DynamicListTemplate.display_order).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        category_id: Optional[int] = None,
        is_free: Optional[bool] = None,
        country_code: Optional[str] = None,
    ) -> int:
        query = db.query(DynamicListTemplate)

        if category_id is not None:
            # Filter by category through junction table
            query = query.join(
                DynamicListTemplateCategoryAssociation,
                DynamicListTemplate.id == DynamicListTemplateCategoryAssociation.template_id
            ).filter(DynamicListTemplateCategoryAssociation.category_id == category_id)

        if is_free is not None:
            query = query.filter(DynamicListTemplate.is_free == is_free)

        if country_code:
            query = query.filter(DynamicListTemplate.country_code == country_code)

        return query.count()

    def remove(self, db: Session, *, id: int) -> DynamicListTemplate:
        obj = db.query(DynamicListTemplate).filter(DynamicListTemplate.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj


dynamic_list_template = CRUDDynamicListTemplate(DynamicListTemplate)
