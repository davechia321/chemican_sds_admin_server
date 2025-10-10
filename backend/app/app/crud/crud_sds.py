import copy
import re
import datetime
import uuid

from typing import List, Optional, Tuple, Callable, Union, Type

from app.constant.enum import LanguageId, StatusId
from app.crud.base import CRUDBase
from app.libs.query import generateRegex
from app.models import (AdminUser, AssistantLog, AssistantLogCannotAnalysis,
                        AssistantLogCrossCheck, Company,
                        Department, MLaw, MRegulation, Sds, SdsDepartment,
                        SdsProduct, SdsSection1Importer,
                        SdsSection1Manufacturer, SdsSection2,
                        SdsSection2Hazard, SdsSection2Label, SdsSection3,
                        SdsSection3Cas, SdsSection3Material, SdsSection3ImpurityMaterial, SdsSection3ImpurityCas, SdsSection8,
                        SdsSection8ACGIH, SdsSection8ACGIHCas,
                        SdsSection8ACGIHMaterial, SdsSection8DNELDMEL,
                        SdsSection8DNELDMELCas, SdsSection8DNELDMELMaterial,
                        SdsSection8JSOH, SdsSection8JSOHCas,
                        SdsSection8JSOHMaterial, SdsSection9,
                        SdsSection9BoilingPoint, SdsSection9FlashPoint,
                        SdsSection14, SdsSection15, SdsSection15Cas,
                        SdsSection15Material, SdsSectionUpdatedByAi, SdsTag,
                        SdsType, SdsAssignee, User)
from app.models.user_reanalysis_comment import UserReanalysisComment
from app.schemas.sds import SdsCreate, SdsUpdate, SdsUpdateStatusId
from sqlalchemy import func, or_, text
from sqlalchemy.orm import Session, joinedload, noload, subqueryload
from sqlalchemy.sql.expression import and_, case, nullslast


class CRUDSds(CRUDBase[Sds, SdsCreate, SdsUpdate]):
    def get_sds(
        self,
        db: Session,
        *,
        uuid: str,
        has_product: bool = False,
        has_section1: bool = False,
        has_section2: bool = False,
        has_section3: bool = False,
        has_section8: bool = False,
        has_section8_acgih: bool = False,
        has_section8_jsoh: bool = False,
        has_section8_dnel_dmel: bool = False,
        has_section9: bool = False,
        has_section14: bool = False,
        has_section15: bool = False,
        has_assistant_log: bool = False,
        has_assistant_log_cross_check: bool = False,
        has_assistant_log_cannot_analysis: bool = False,
        has_user_reanalysis_comment: bool = False,
        has_sds_type: bool = False,
        is_order_by_desc: bool = False,
    ) -> Optional[Sds]:
        query = (db.query(Sds)
                 .options(joinedload(Sds.departments))
                 # TODO: Userに対するload_onlyは期待した動作をしていない
                 .options(joinedload(Sds.created_user).load_only(
                        User.uuid,
                        User.first_name,
                        User.last_name,
                        User.middle_name,
                        User.email,
                    ))
                 .options(joinedload(Sds.updated_user).load_only(
                        User.uuid,
                        User.first_name,
                        User.last_name,
                        User.middle_name,
                        User.email,
                    ))
                 .options(joinedload(Sds.dynamic_list_result))
                 .options(joinedload(Sds.tags))
                 .filter(Sds.uuid == uuid).filter(Sds.deleted_at.is_(None)))

        if has_assistant_log is True:
            query = query.options(
                subqueryload(Sds.assistant_logs).options(
                    subqueryload(AssistantLog.user).load_only(
                        AdminUser.uuid,
                        AdminUser.email,
                        AdminUser.last_name,
                        AdminUser.first_name,
                        AdminUser.middle_name,
                    )
                )
            )

        if has_assistant_log_cross_check is True:
            query = query.options(
                subqueryload(Sds.assistant_log_cross_checks).options(
                    subqueryload(AssistantLogCrossCheck.user).load_only(
                        AdminUser.uuid,
                        AdminUser.email,
                        AdminUser.last_name,
                        AdminUser.first_name,
                        AdminUser.middle_name,
                    )
                )
            )
        if has_assistant_log_cannot_analysis is True:
            query = query.options(subqueryload(
                Sds.assistant_log_cannot_analysis))
        if has_product is True:
            query = query.options(subqueryload(Sds.sds_products))
        if has_section1 is True:
            query = query.options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section1_importers,)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section1_manufacturers,)
            )
        if has_section2 is True:
            query = (
                query.options(
                    subqueryload(Sds.sds_products, SdsProduct.sds_section2_list).options(
                        subqueryload(SdsSection2.sds_section2_hazard_list)
                    )
                )
                .options(subqueryload(Sds.sds_products, SdsProduct.sds_section2_label))
            )
        if has_section3 is True:
            query = query.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(  # noqa E501
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
                    ),
                    subqueryload(SdsSection3.impurity_list).options(
                        subqueryload(SdsSection3ImpurityMaterial.cas_list)
                    )
                )
            )
        if has_section8 is True:
            query = query.options(subqueryload(Sds.sds_section8_list))
        if has_section8_acgih is True:
            query = query.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_acgih_list
                ).options(
                    subqueryload(SdsSection8ACGIH.material_list).options(
                        subqueryload(SdsSection8ACGIHMaterial.cas_list)
                    )
                )
            )
        if has_section8_jsoh is True:
            query = query.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_jsoh_list
                ).options(
                    subqueryload(SdsSection8JSOH.material_list).options(
                        subqueryload(SdsSection8JSOHMaterial.cas_list)
                    )
                )
            )
        if has_section8_dnel_dmel is True:
            query = query.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_dnel_dmel_list
                ).options(
                    subqueryload(SdsSection8DNELDMEL.material_list).options(
                        subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                    )
                )
            )
        if has_section9 is True:
            query = query.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section9_list)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section9_flash_point_list)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section9_boiling_point_list)
            )
        if has_section14 is True:
            query = query.options(subqueryload(Sds.sds_section14))
        if has_section15 is True:
            query = query.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(  # noqa E501
                    subqueryload(SdsSection15.material_list).options(
                        subqueryload(SdsSection15Material.cas_list)
                    )
                )
            )
        if has_user_reanalysis_comment is True:
            query = query.options(
                subqueryload(Sds.user_reanalysis_comment).options(
                    subqueryload(UserReanalysisComment.user).load_only(
                        User.uuid,
                        User.first_name,
                        User.last_name,
                        User.middle_name,
                        User.email,
                    )
                )
            )
        if has_sds_type is True:
            query = query.options(subqueryload(Sds.sds_type))

        sds = query.first()

        return sds

    def get_uuid_by_keywords(
            self,
            db: Session,
            *,
            keyword_list: List[str],
    ):
        common_uuid_list = set()
        for i, keyword in enumerate(keyword_list):
            escaped_keyword = re.escape(keyword.lower())

            sds_uuid_list = set()

            sds_list_from_sds = db.query(Sds).filter(
                (func.lower(Sds.name)).regexp_match(generateRegex(escaped_keyword))).where(Sds.deleted_at.is_(None)).all()
            for sds in sds_list_from_sds:
                sds_uuid_list.add(sds.uuid)

            sds_list_from_sds_product = db.query(SdsProduct.sds_id).filter(func.lower(SdsProduct.name).regexp_match(generateRegex(escaped_keyword))).where(SdsProduct.deleted_at.is_(None)).all()  # noqa
            for product in sds_list_from_sds_product:
                sds_uuid_list.add(product.sds_id)

            sds_list_from_material = db.query(SdsSection3Material.sds_id).filter(func.lower(SdsSection3Material.material_name).regexp_match(generateRegex(escaped_keyword))).where(SdsSection3Material.deleted_at.is_(None)).all()  # noqa
            for material in sds_list_from_material:
                sds_uuid_list.add(material.sds_id)

            sds_list_cas = db.query(SdsSection3Cas.sds_id).filter(func.lower(SdsSection3Cas.cas_number).regexp_match(generateRegex(escaped_keyword))).where(SdsSection3Cas.deleted_at.is_(None)).all()  # noqa
            for cas in sds_list_cas:
                sds_uuid_list.add(cas.sds_id)

            sds_list_impurity_material = db.query(SdsSection3ImpurityMaterial.sds_id).filter(func.lower(SdsSection3ImpurityMaterial.material_name).regexp_match(generateRegex(escaped_keyword))).where(SdsSection3ImpurityMaterial.deleted_at.is_(None)).all()  # noqa
            for material in sds_list_impurity_material:
                sds_uuid_list.add(material.sds_id)

            sds_list_impurity_cas = db.query(SdsSection3ImpurityCas.sds_id).filter(func.lower(SdsSection3ImpurityCas.cas_number).regexp_match(generateRegex(escaped_keyword))).where(SdsSection3ImpurityCas.deleted_at.is_(None)).all()  # noqa
            for cas in sds_list_impurity_cas:
                sds_uuid_list.add(cas.sds_id)

            law_id_row_list = db.query(MLaw.id).filter(func.lower(
                MLaw.name).regexp_match(generateRegex(escaped_keyword))).all()
            law_ids = set(x.id for x in law_id_row_list)
            regulation_id_row_list = (db.query(MRegulation.id)
                                        .filter(func.lower(MRegulation.name).regexp_match(generateRegex(escaped_keyword))).all())
            regulation_ids = set(x.id for x in regulation_id_row_list)
            sds_list_from_section15 = (db.query(SdsSection15.sds_id)
                                        .filter(or_(SdsSection15.law_id.in_(law_ids),
                                                    SdsSection15.regulation1_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation2_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation3_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation4_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation5_id.in_(regulation_ids)))
                                        .where(SdsSection15.deleted_at.is_(None))
                                        .all())
            for item in sds_list_from_section15:
                sds_uuid_list.add(item.sds_id)

            if i == 0:
                common_uuid_list |= sds_uuid_list
            else:
                common_uuid_list &= sds_uuid_list

        for keyword in keyword_list:
            common_uuid_list.add(keyword)

        return common_uuid_list

    def get_sdses(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
        keyword_list: List[str] = [],
        company_id: str = "",
        status_id_list: list[int] = StatusId.to_list(),
        created_at: str = "",
        revised_at: str = "",
        user_id_list: list[str] = [],
        department_id_list: list[str] = [],
        tag_id_list: list[int] = [],
        show_deleted_sds: bool = False,
        has_product: bool = False,
        has_section1: bool = False,
        has_section2: bool = False,
        has_section3: bool = False,
        has_section8: bool = False,
        has_section8_acgih: bool = False,
        has_section8_jsoh: bool = False,
        has_section8_dnel_dmel: bool = False,
        has_section9: bool = False,
        has_section14: bool = False,
        has_section15: bool = False,
        has_assistant_log: bool = False,
        has_assistant_log_cross_check: bool = False,
        has_assistant_log_cannot_analysis: bool = False,
        has_user_reanalysis_comment: bool = False,
        has_sds_type: bool = False,
        is_order_by_desc: bool = False,
    ) -> List[Sds]:
        # 検索条件に合致するSDSのUUIDを取得する
        common_uuid_list_by_keyword = set()
        common_uuid_list_by_tag = set()
        if keyword_list:
            common_uuid_list_by_keyword = self.get_uuid_by_keywords(db, keyword_list=keyword_list)
        if tag_id_list:
            common_uuid_list_by_tag = db.query(SdsTag.sds_id).filter(SdsTag.tag_id.in_(tag_id_list)).all()
            common_uuid_list_by_tag = set(x.sds_id for x in common_uuid_list_by_tag)

        subquery = (
            db.query(Sds)
            .join(Sds.company)
            .options(noload(Sds.assistant_log_cross_checks))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .filter(Sds.status_id.in_(status_id_list))
        )

        if len(user_id_list) > 0:
            subquery = subquery.filter(Sds.created_by.in_(user_id_list))
        if keyword_list:
            subquery = subquery.filter(Sds.uuid.in_(common_uuid_list_by_keyword))
        if tag_id_list:
            subquery = subquery.filter(Sds.uuid.in_(common_uuid_list_by_tag))

        if company_id != "":
            subquery = subquery.filter(Sds.company_id == company_id)

        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))

        if len(department_id_list) > 0:
            subquery = subquery.join(SdsDepartment, and_(SdsDepartment.sds_id == Sds.uuid, SdsDepartment.department_id.in_(department_id_list)))

        order_conditions = []
        if revised_at in ['asc', 'desc'] or created_at in ['asc', 'desc']:

            if revised_at == 'asc':
                order_conditions.append(Sds.revised_at.asc())
            elif revised_at == 'desc':
                order_conditions.append(Sds.revised_at.desc())

            if created_at == 'asc':
                order_conditions.append(Sds.created_at.asc())
            elif created_at == 'desc':
                order_conditions.append(Sds.created_at.desc())

            order_conditions.append(case([(Company.plan_id == 0, 1)], else_=2))

        else:
            order_conditions.append(case([(Company.plan_id == 0, 1)], else_=2,))
            order_conditions.append(Sds.created_at.asc() if is_order_by_desc is False else Sds.created_at.desc())

        order_conditions.append(Sds.id.asc())
        subquery = subquery.order_by(*order_conditions).limit(limit).offset(skip).all()

        id_list = [x.uuid for x in subquery]

        db.commit()

        getQuery = (db.query(Sds)
                    .join(Sds.company)
                    .options(joinedload(Sds.created_user).load_only(
                        User.uuid,
                        User.first_name,
                        User.last_name,
                        User.middle_name,
                        User.email,
                    ))
                    .options(joinedload(Sds.updated_user).load_only(
                        User.uuid,
                        User.first_name,
                        User.last_name,
                        User.middle_name,
                        User.email,
                    ))
                    .options(joinedload(Sds.company))
                    .options(joinedload(Sds.departments))
                    .options(joinedload(Sds.tags))
                    .options(joinedload(Sds.sds_section_updated_by_ai))
                    .filter(Sds.uuid.in_(id_list)))
        if has_assistant_log is True:
            getQuery = getQuery.options(
                subqueryload(Sds.assistant_logs).options(
                    subqueryload(AssistantLog.user).load_only(
                        AdminUser.uuid,
                        AdminUser.email,
                        AdminUser.last_name,
                        AdminUser.first_name,
                        AdminUser.middle_name,
                    )
                )
            )

        if has_assistant_log_cross_check is True:
            getQuery = getQuery.options(
                subqueryload(Sds.assistant_log_cross_checks).options(
                    subqueryload(AssistantLogCrossCheck.user).load_only(
                        AdminUser.uuid,
                        AdminUser.email,
                        AdminUser.last_name,
                        AdminUser.first_name,
                        AdminUser.middle_name,
                    )
                )
            )
        if has_assistant_log_cannot_analysis is True:
            getQuery = getQuery.options(
                subqueryload(Sds.assistant_log_cannot_analysis).options(
                    subqueryload(AssistantLogCannotAnalysis.user).load_only(
                        AdminUser.uuid,
                        AdminUser.email,
                        AdminUser.last_name,
                        AdminUser.first_name,
                        AdminUser.middle_name,
                    )
                )
            )
        if has_product is True:
            getQuery = getQuery.options(subqueryload(Sds.sds_products))
        if has_section1 is True:
            getQuery = getQuery.options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section1_importers)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section1_manufacturers)
            )
        if has_section2 is True:
            getQuery = (
                getQuery.options(
                    subqueryload(Sds.sds_products, SdsProduct.sds_section2_list).options(
                        subqueryload(SdsSection2.sds_section2_hazard_list)
                    )
                )
            )
        if has_section3 is True:
            getQuery = getQuery.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(  # noqa E501
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
                    ),
                    subqueryload(SdsSection3.impurity_list).options(
                        subqueryload(SdsSection3ImpurityMaterial.cas_list)
                    )
                )
            )
        if has_section8 is True:
            getQuery = getQuery.options(subqueryload(Sds.sds_section8_list))
        if has_section8_acgih is True:
            getQuery = getQuery.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_acgih_list
                ).options(
                    subqueryload(SdsSection8ACGIH.material_list).options(
                        subqueryload(SdsSection8ACGIHMaterial.cas_list)
                    )
                )
            )
        if has_section8_jsoh is True:
            getQuery = getQuery.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_jsoh_list
                ).options(
                    subqueryload(SdsSection8JSOH.material_list).options(
                        subqueryload(SdsSection8JSOHMaterial.cas_list)
                    )
                )
            )
        if has_section8_dnel_dmel is True:
            getQuery = getQuery.options(
                subqueryload(
                    Sds.sds_products, SdsProduct.sds_section8_dnel_dmel_list
                ).options(
                    subqueryload(SdsSection8DNELDMEL.material_list).options(
                        subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                    )
                )
            )
        if has_section9 is True:
            getQuery = getQuery.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section9_list)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section9_flash_point_list)
            ).options(
                subqueryload(Sds.sds_products,
                             SdsProduct.sds_section9_boiling_point_list)
            )
        if has_section14 is True:
            getQuery = getQuery.options(subqueryload(Sds.sds_section14))
        if has_section15 is True:
            getQuery = getQuery.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(  # noqa E501
                    subqueryload(SdsSection15.material_list).options(
                        subqueryload(SdsSection15Material.cas_list)
                    )
                )
            )
        if has_user_reanalysis_comment is True:
            getQuery = getQuery.options(
                subqueryload(Sds.user_reanalysis_comment))
        if has_sds_type is True:
            getQuery = getQuery.options(subqueryload(Sds.sds_type))

        sdses = getQuery.order_by(*order_conditions).all()

        return sdses

    def get_sdses_by_uuid(
        self, db: Session, *, uuid_list: List[str] = [],
    ) -> List[Sds]:
        sdses = (
            db.query(Sds)
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.uuid.in_(uuid_list))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.assistant_log_cross_checks))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .order_by(Sds.created_at.desc(), Sds.id.asc())
            .all()
        )
        res = copy.deepcopy(sdses)
        db.commit()
        return res

    def get_sds_by_timestamp_and_replaced_name(
        self, db: Session, *, timestamp: int = 0, replaced_name: str = "",
    ) -> Sds:
        return (
            db.query(Sds)
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.replaced_name == replaced_name)
            .filter(Sds.timestamp == timestamp)
            .first()
        )

    def get_expired_sdses_from_first_check_processing(
        self,
        db: Session,
        *,
        expired_days: int = 7,
        status_id: int = StatusId.FIRST_CHECK_PROCESSING,
        show_deleted_sds: bool = False,
    ) -> List[Sds]:
        sdses = (
            db.query(Sds)
            .join(Sds.company)
            .options(
                subqueryload(Sds.assistant_logs).options(
                    subqueryload(AssistantLog.user)
                )
            )
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .options(noload(Sds.sds_type))
            .options(noload(Sds.assistant_log_cannot_analysis))
            .filter(
                AssistantLog.started_at <= datetime.datetime.now(
                ) - datetime.timedelta(days=expired_days)
            )
            .filter(Sds.status_id == status_id)
            .order_by(Sds.created_at.asc(), Sds.id.asc())
            .all()
        )

        db.flush()
        return sdses

    def get_expired_sdses_from_second_check_processing(
        self,
        db: Session,
        *,
        expired_days: int = 7,
        status_id: int = StatusId.SECOND_CHECK_PROCESSING,
        show_deleted_sds: bool = False,
    ) -> List[Sds]:
        sdses = (
            db.query(Sds)
            .join(Sds.company)
            .options(
                subqueryload(Sds.assistant_log_cross_checks).options(
                    subqueryload(AssistantLogCrossCheck.user)
                )
            )
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .options(noload(Sds.sds_type))
            .options(noload(Sds.assistant_log_cannot_analysis))
            .filter(
                AssistantLogCrossCheck.started_at <= datetime.datetime.now() -
                datetime.timedelta(days=expired_days)
            )
            .filter(Sds.status_id == status_id)
            .order_by(Sds.created_at.asc(), Sds.id.asc())
            .all()
        )

        db.flush()
        return sdses

    def count_sdses(
        self,
        db: Session,
        *,
        status_id_list: list[int] = StatusId.to_list(),
        user_id_list: list[str] = [],
        company_id: str = "",
        keyword_list: List[str] = [],
        department_id_list: list[str] = [],
        tag_id_list: list[int] = [],
        show_deleted_sds: bool = False,
    ) -> int:
        # 検索条件に合致するSDSのUUIDを取得する
        common_uuid_list_by_keyword = set()
        common_uuid_list_by_tag = set()
        if keyword_list:
            common_uuid_list_by_keyword = self.get_uuid_by_keywords(db, keyword_list=keyword_list)
        if tag_id_list:
            common_uuid_list_by_tag = db.query(SdsTag.sds_id).filter(SdsTag.tag_id.in_(tag_id_list)).all()
            common_uuid_list_by_tag = set(x.sds_id for x in common_uuid_list_by_tag)

        subquery = (
            db.query(Sds)
            .options(noload(Sds.assistant_log_cross_checks))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .filter(Sds.status_id.in_(status_id_list))
        )

        if len(user_id_list) > 0:
            subquery = subquery.filter(Sds.created_by.in_(user_id_list))

        if keyword_list:
            subquery = subquery.filter(Sds.uuid.in_(common_uuid_list_by_keyword))
        if tag_id_list:
            subquery = subquery.filter(Sds.uuid.in_(common_uuid_list_by_tag))
        if department_id_list:
            query = query.join(SdsDepartment, and_(SdsDepartment.sds_id == Sds.uuid, SdsDepartment.department_id.in_(department_id_list)))
        if company_id != "":
            subquery = subquery.filter(Sds.company_id == company_id)
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))
        return subquery.group_by(Sds).count()

    def all_sdses_condition(
        self,
        db: Session,
        *,
        status_id_list: list[int] = StatusId.to_list(),
        user_id_list: list[str] = [],
        company_id: str = "",
        keyword_list: List[str] = [],
        department_id_list: list[str] = [],
        tag_id_list: list[int] = [],
        show_deleted_sds: bool = False,
    ) -> List[Sds]:
        # 検索条件に合致するSDSのUUIDを取得する
        common_uuid_list = set()
        if keyword_list:
            common_uuid_list = self.get_uuid_by_keywords(db, keyword_list=keyword_list)

        query = (
            db.query(Sds)
            .options(noload(Sds.assistant_log_cross_checks))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .filter(Sds.status_id.in_(status_id_list))
        )

        if user_id_list:
            query = query.filter(Sds.created_by.in_(user_id_list))

        if keyword_list:
            query = query.filter(Sds.uuid.in_(common_uuid_list))

        if department_id_list:
            query = query.join(SdsDepartment, and_(SdsDepartment.sds_id == Sds.uuid, SdsDepartment.department_id.in_(department_id_list)))

        if company_id:
            query = query.filter(Sds.company_id == company_id)

        if not show_deleted_sds:
            query = query.filter(Sds.deleted_at.is_(None))

        # Finalize the query with .all() after applying all filters
        sdses = query.all()
        return sdses

    def create(self, db: Session, *, obj_in: SdsCreate) -> Sds:
        db_obj = Sds(
            uuid=obj_in.uuid,
            name=obj_in.name,
            replaced_name=obj_in.replaced_name,
            timestamp=obj_in.timestamp,
            company_id=obj_in.company_id,
            status_id=obj_in.status_id,
            note=obj_in.note,
            admin_note=obj_in.admin_note,
            created_by=obj_in.created_by,
            updated_by=obj_in.updated_by,
            published_at=obj_in.published_at,
            revised_at=obj_in.revised_at,
            deleted_at=obj_in.deleted_at,
            sds_products=[
                SdsProduct(
                    name=p.name,
                    sds_id=p.sds_id,
                    sds_section2_label=SdsSection2Label(
                        sds_id=obj_in.uuid,
                        bomb=p.sds_section2_label.bomb,  # noqa E501
                        fire=p.sds_section2_label.fire,  # noqa E501
                        fire_circle=p.sds_section2_label.fire_circle,  # noqa E501
                        gas=p.sds_section2_label.gas,  # noqa E501
                        toxic=p.sds_section2_label.toxic,  # noqa E501
                        corrosion=p.sds_section2_label.corrosion,  # noqa E501
                        exclamation=p.sds_section2_label.exclamation,  # noqa E501
                        health=p.sds_section2_label.health,  # noqa E501
                        environment=p.sds_section2_label.environment,  # noqa E501
                        signal_words=p.sds_section2_label.signal_words,  # noqa E501
                    ),
                    sds_section2_list=[
                        SdsSection2(
                            sds_id=section2.sds_id,
                            sds_product_id=None,
                            item_id=section2.item_id,
                            category_id=section2.category_id,
                            sds_section2_hazard_list=[
                                SdsSection2Hazard(
                                    sds_id=obj_in.uuid,
                                    sds_section2_id=0,
                                    hazard_id=hazard.hazard_id,
                                    deleted_at=hazard.deleted_at,
                                ) for hazard in section2.sds_section2_hazard_list
                            ],
                            deleted_at=None,
                        )
                        for section2 in p.sds_section2_list
                    ],
                    sds_section3=SdsSection3(
                        sds_id=obj_in.uuid,
                        composition_id=p.sds_section3.composition_id,
                        synonyms=p.sds_section3.synonyms,
                        aliases=p.sds_section3.aliases,
                        chemical_properties=p.sds_section3.chemical_properties,
                        sds_product_id=0,
                        material_list=[
                            SdsSection3Material(
                                sds_id=obj_in.uuid,
                                sds_section3_id=ss3.sds_section3_id,
                                material_name=ss3.material_name,
                                concentration=ss3.concentration,
                                encs_number=ss3.encs_number,
                                ishl_number=ss3.ishl_number,
                                is_stated=ss3.is_stated,
                                concentration_inequality_sign=ss3.concentration_inequality_sign,  # noqa E501
                                concentration_unit=ss3.concentration_unit,
                                concentration_min=ss3.concentration_min,
                                concentration_max=ss3.concentration_max,
                                cas_list=[
                                    SdsSection3Cas(
                                        sds_id=obj_in.uuid,
                                        sds_section3_material_id=0,
                                        cas_number=c.cas_number,
                                    )
                                    for c in ss3.cas_list
                                ],
                            )
                            for ss3 in p.sds_section3.material_list
                        ],
                        impurity_list=[
                            SdsSection3ImpurityMaterial(
                                sds_id=obj_in.uuid,
                                sds_section3_id=ss3.sds_section3_id,
                                material_name=ss3.material_name,
                                concentration=ss3.concentration,
                                encs_number=ss3.encs_number,
                                ishl_number=ss3.ishl_number,
                                is_stated=ss3.is_stated,
                                concentration_inequality_sign=ss3.concentration_inequality_sign,  # noqa E501
                                concentration_unit=ss3.concentration_unit,
                                concentration_min=ss3.concentration_min,
                                concentration_max=ss3.concentration_max,
                                cas_list=[
                                    SdsSection3ImpurityCas(
                                        sds_id=obj_in.uuid,
                                        sds_section3_impurity_material_id=0,
                                        cas_number=c.cas_number,
                                    )
                                    for c in getattr(ss3, 'cas_list', []) or []
                                ],
                            )
                            for ss3 in getattr(p.sds_section3, 'impurity_list', []) or []
                        ],
                    ),
                    sds_section1_importers=[
                        SdsSection1Importer(
                            sds_id=obj_in.uuid,
                            name=ssi.name,
                            address=ssi.address,
                            department=ssi.department,
                            phone=ssi.phone,
                            email=ssi.email,
                        )
                        for ssi in p.sds_section1_importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1Manufacturer(
                            sds_id=obj_in.uuid,
                            name=ssm.name,
                            address=ssm.address,
                            department=ssm.department,
                            phone=ssm.phone,
                            email=ssm.email,
                        )
                        for ssm in p.sds_section1_manufacturers
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOH(
                            sds_id=obj_in.uuid,
                            category_concentration_id=section8.category_concentration_id,  # noqa E501
                            category_dust_id=section8.category_dust_id,
                            category_dust_respirable_id=section8.category_dust_respirable_id,  # noqa E501
                            concentration=section8.concentration,
                            concentration_note=section8.concentration_note,
                            concentration_unit=section8.concentration_unit,
                            amount=section8.amount,
                            amount_note=section8.amount_note,
                            amount_unit=section8.amount_unit,
                            other=section8.other,
                            material_list=[
                                SdsSection8JSOHMaterial(
                                    sds_id=obj_in.uuid,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCas(
                                            sds_id=obj_in.uuid,
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_jsoh_list
                    ],
                    sds_section8_dnel_dmel_list=[
                        SdsSection8DNELDMEL(
                            sds_id=obj_in.uuid,
                            category_user_id=section8.category_user_id,
                            category_term_id=section8.category_term_id,
                            category_dust_route_id=section8.category_dust_route_id,  # noqa E501
                            category_measurement_id=section8.category_measurement_id,  # noqa E501
                            concentration=section8.concentration,
                            concentration_note=section8.concentration_note,
                            concentration_unit=section8.concentration_unit,
                            amount=section8.amount,
                            amount_note=section8.amount_note,
                            amount_unit=section8.amount_unit,
                            other=section8.other,
                            material_list=[
                                SdsSection8DNELDMELMaterial(
                                    sds_id=obj_in.uuid,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCas(
                                            sds_id=obj_in.uuid,
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_dnel_dmel_list
                    ],
                    sds_section8_acgih_list=[
                        SdsSection8ACGIH(
                            sds_id=obj_in.uuid,
                            category_id=section8.category_id,
                            concentration=section8.concentration,
                            concentration_note=section8.concentration_note,
                            concentration_unit=section8.concentration_unit,
                            amount=section8.amount,
                            amount_note=section8.amount_note,
                            amount_unit=section8.amount_unit,
                            other=section8.other,
                            material_list=[
                                SdsSection8ACGIHMaterial(
                                    sds_id=obj_in.uuid,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCas(
                                            sds_id=obj_in.uuid,
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_acgih_list
                    ],
                    sds_section9_list=[
                        SdsSection9(
                            sds_id=obj_in.uuid,
                            condition=section9.condition,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                        )
                        for section9 in p.sds_section9_list
                    ],
                    sds_section9_flash_point_list=[
                        SdsSection9FlashPoint(
                            sds_id=obj_in.uuid,
                            unit_id=flash_point.unit_id,  # noqa E501
                            flash_point_min=flash_point.flash_point_min,  # noqa E501
                            flash_point_max=flash_point.flash_point_max,  # noqa E501
                            flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                            measurement_method=flash_point.measurement_method,  # noqa E501
                            deleted_at=None,
                        )
                        for flash_point in p.sds_section9_flash_point_list
                    ],
                    sds_section9_boiling_point_list=[
                        SdsSection9BoilingPoint(
                            sds_id=obj_in.uuid,
                            unit_id=boiling_point.unit_id,  # noqa E501
                            boiling_point_min=boiling_point.boiling_point_min,  # noqa E501
                            boiling_point_max=boiling_point.boiling_point_max,  # noqa E501
                            boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                            measurement_method=boiling_point.measurement_method,  # noqa E501
                        )
                        for boiling_point in p.sds_section9_boiling_point_list
                    ],
                    sds_section15_list=[
                        SdsSection15(
                            sds_id=obj_in.uuid,
                            sds_product_id=0,
                            law_id=section15.law_id,
                            regulation1_id=section15.regulation1_id,
                            regulation2_id=section15.regulation2_id,
                            regulation3_id=section15.regulation3_id,
                            regulation4_id=section15.regulation4_id,
                            regulation5_id=section15.regulation5_id,
                            applicable_id=section15.applicable_id,
                            applicable=True if section15.applicable_id == 1 else False,
                            text=section15.text,
                            material_list=[
                                SdsSection15Material(
                                    sds_id=obj_in.uuid,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection15Cas(
                                            sds_id=obj_in.uuid,
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section15.material_list
                            ],
                        )
                        for section15 in p.sds_section15_list
                    ],
                )
                for p in obj_in.sds_products
            ],
            sds_section8_list=[
                SdsSection8(
                    sds_id=obj_in.uuid, skin_protection=section8.skin_protection,  # noqa E501
                )
                for section8 in obj_in.sds_section8_list
            ],
            sds_section14=SdsSection14(
                sds_id=obj_in.uuid,
                un_number="|".join(obj_in.sds_section14.un_number_list),
                un_number_list=obj_in.sds_section14.un_number_list,
                deleted_at=None,
            ),
            sds_type=SdsType(
                sds_id=obj_in.uuid,
                language_id=LanguageId.JA,
                fee=0,
                is_embedded=False,
                deleted_at=None,
            ),
            sds_section_updated_by_ai=SdsSectionUpdatedByAi(
                sds_id=obj_in.uuid,
                is_updated_section0=False,
                is_updated_product=False,
                is_updated_section1=False,
                is_updated_section2_ghs=False,
                is_updated_section2_label=False,
                is_updated_section3=False,
                is_updated_section8=False,
                is_updated_section8_acgih=False,
                is_updated_section8_jsoh=False,
                is_updated_section8_dnel_dmel=False,
                is_updated_section9=False,
                is_updated_section14=False,
                is_updated_section15=False,
                deleted_at=None,
            ),
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def create_bulk(
        self,
        db: Session,
        *,
        list_obj_in: list[SdsCreate],
    ) -> list[Sds]:
        list_db_obj = [
            Sds(
                uuid=obj_in.uuid,
                name=obj_in.name,
                replaced_name=obj_in.replaced_name,
                timestamp=obj_in.timestamp,
                company_id=obj_in.company_id,
                status_id=obj_in.status_id,
                note=obj_in.note,
                admin_note=obj_in.admin_note,
                created_by=obj_in.created_by,
                updated_by=obj_in.updated_by,
                published_at=obj_in.published_at,
                revised_at=obj_in.revised_at,
                deleted_at=obj_in.deleted_at,
                sds_products=[
                    SdsProduct(
                        name=p.name,
                        sds_id=p.sds_id,
                        sds_section2_label=SdsSection2Label(
                            sds_id=obj_in.uuid,
                            sds_product_id=None,
                            bomb=p.sds_section2_label.bomb,
                            fire=p.sds_section2_label.fire,
                            fire_circle=p.sds_section2_label.fire_circle,
                            gas=p.sds_section2_label.gas,
                            toxic=p.sds_section2_label.toxic,
                            corrosion=p.sds_section2_label.corrosion,
                            exclamation=p.sds_section2_label.exclamation,
                            health=p.sds_section2_label.health,
                            environment=p.sds_section2_label.environment,
                            signal_words=p.sds_section2_label.signal_words,
                        ),
                        sds_section2_list=[
                            SdsSection2(
                                sds_id=section2.sds_id,
                                sds_product_id=None,
                                item_id=section2.item_id,
                                category_id=section2.category_id,
                                sds_section2_hazard_list=[
                                    SdsSection2Hazard(
                                        id=hazard.id,
                                        sds_id=obj_in.uuid,
                                        sds_section2_id=hazard.sds_section2_id,
                                        hazard_id=hazard.hazard_id,
                                        deleted_at=hazard.deleted_at,
                                    ) for hazard in section2.sds_section2_hazard_list
                                ],
                                deleted_at=None,
                            )
                            for section2 in p.sds_section2_list
                        ],
                        sds_section3=SdsSection3(
                            sds_id=obj_in.uuid,
                            composition_id=p.sds_section3.composition_id,
                            synonyms=p.sds_section3.synonyms,
                            aliases=p.sds_section3.aliases,
                            chemical_properties=p.sds_section3.chemical_properties,
                            sds_product_id=0,
                            material_list=[
                                SdsSection3Material(
                                    sds_id=obj_in.uuid,
                                    sds_section3_id=ss3.sds_section3_id,
                                    material_name=ss3.material_name,
                                    concentration=ss3.concentration,
                                    encs_number=ss3.encs_number,
                                    ishl_number=ss3.ishl_number,
                                    is_stated=ss3.is_stated,
                                    concentration_inequality_sign=ss3.concentration_inequality_sign,  # noqa E501
                                    concentration_unit=ss3.concentration_unit,
                                    concentration_min=ss3.concentration_min,
                                    concentration_max=ss3.concentration_max,
                                    cas_list=[
                                        SdsSection3Cas(
                                            sds_id=obj_in.uuid,
                                            cas_number=c.cas_number,
                                        )
                                        for c in ss3.cas_list
                                    ],
                                )
                                for ss3 in p.sds_section3.material_list
                            ],
                            impurity_list=[
                                SdsSection3ImpurityMaterial(
                                    sds_id=obj_in.uuid,
                                    sds_section3_id=ss3.sds_section3_id,
                                    material_name=ss3.material_name,
                                    concentration=ss3.concentration,
                                    encs_number=ss3.encs_number,
                                    ishl_number=ss3.ishl_number,
                                    is_stated=ss3.is_stated,
                                    concentration_inequality_sign=ss3.concentration_inequality_sign,  # noqa E501
                                    concentration_unit=ss3.concentration_unit,
                                    concentration_min=ss3.concentration_min,
                                    concentration_max=ss3.concentration_max,
                                    cas_list=[
                                        SdsSection3ImpurityCas(
                                            sds_id=obj_in.uuid,
                                            cas_number=c.cas_number,
                                        )
                                        for c in getattr(ss3, 'cas_list', []) or []
                                    ],
                                )
                                for ss3 in getattr(p.sds_section3, 'impurity_list', []) or []
                            ],
                        ),
                        sds_section15_list=[
                            SdsSection15(
                                sds_id=obj_in.uuid,
                                sds_product_id=0,
                                law_id=section15.law_id,
                                regulation1_id=section15.regulation1_id,
                                regulation2_id=section15.regulation2_id,
                                regulation3_id=section15.regulation3_id,
                                regulation4_id=section15.regulation4_id,
                                regulation5_id=section15.regulation5_id,
                                applicable_id=section15.applicable_id,
                                applicable=True if section15.applicable_id == 1 else False,
                                text=section15.text,
                                material_list=[
                                    SdsSection15Material(
                                        sds_id=obj_in.uuid,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection15Cas(
                                                sds_id=obj_in.uuid,
                                                cas_number=cas.cas_number,
                                            )
                                            for cas in material.cas_list
                                        ],
                                    )
                                    for material in section15.material_list
                                ],
                            )
                            for section15 in p.sds_section15_list
                        ],
                        sds_section1_importers=[
                            SdsSection1Importer(
                                sds_id=obj_in.uuid,
                                name=ssi.name,
                                address=ssi.address,
                                department=ssi.department,
                                phone=ssi.phone,
                                email=ssi.email,
                            )
                            for ssi in p.sds_section1_importers
                        ],
                        sds_section1_manufacturers=[
                            SdsSection1Manufacturer(
                                sds_id=obj_in.uuid,
                                name=ssm.name,
                                address=ssm.address,
                                department=ssm.department,
                                phone=ssm.phone,
                                email=ssm.email,
                            )
                            for ssm in p.sds_section1_manufacturers
                        ],
                        sds_section8_jsoh_list=[
                            SdsSection8JSOH(
                                sds_id=obj_in.uuid,
                                category_concentration_id=section8.category_concentration_id,  # noqa E501
                                category_dust_id=section8.category_dust_id,
                                category_dust_respirable_id=section8.category_dust_respirable_id,  # noqa E501
                                concentration=section8.concentration,
                                concentration_note=section8.concentration_note,
                                concentration_unit=section8.concentration_unit,
                                amount=section8.amount,
                                amount_note=section8.amount_note,
                                amount_unit=section8.amount_unit,
                                other=section8.other,
                                material_list=[
                                    SdsSection8JSOHMaterial(
                                        sds_id=obj_in.uuid,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8JSOHCas(
                                                sds_id=obj_in.uuid,
                                                cas_number=cas.cas_number,
                                            )
                                            for cas in material.cas_list
                                        ],
                                    )
                                    for material in section8.material_list
                                ],
                            )
                            for section8 in p.sds_section8_jsoh_list
                        ],
                        sds_section8_dnel_dmel_list=[
                            SdsSection8DNELDMEL(
                                sds_id=obj_in.uuid,
                                category_user_id=section8.category_user_id,
                                category_term_id=section8.category_term_id,
                                category_dust_route_id=section8.category_dust_route_id,  # noqa E501
                                category_measurement_id=section8.category_measurement_id,  # noqa E501
                                concentration=section8.concentration,
                                concentration_note=section8.concentration_note,
                                concentration_unit=section8.concentration_unit,
                                amount=section8.amount,
                                amount_note=section8.amount_note,
                                amount_unit=section8.amount_unit,
                                other=section8.other,
                                material_list=[
                                    SdsSection8DNELDMELMaterial(
                                        sds_id=obj_in.uuid,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8DNELDMELCas(
                                                sds_id=obj_in.uuid,
                                                cas_number=cas.cas_number,
                                            )
                                            for cas in material.cas_list
                                        ],
                                    )
                                    for material in section8.material_list
                                ],
                            )
                            for section8 in p.sds_section8_dnel_dmel_list
                        ],
                        sds_section8_acgih_list=[
                            SdsSection8ACGIH(
                                sds_id=obj_in.uuid,
                                category_id=section8.category_id,
                                concentration=section8.concentration,
                                concentration_note=section8.concentration_note,
                                concentration_unit=section8.concentration_unit,
                                amount=section8.amount,
                                amount_note=section8.amount_note,
                                amount_unit=section8.amount_unit,
                                other=section8.other,
                                material_list=[
                                    SdsSection8ACGIHMaterial(
                                        sds_id=obj_in.uuid,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8ACGIHCas(
                                                sds_id=obj_in.uuid,
                                                cas_number=cas.cas_number,
                                            )
                                            for cas in material.cas_list
                                        ],
                                    )
                                    for material in section8.material_list
                                ],
                            )
                            for section8 in p.sds_section8_acgih_list
                        ],
                        sds_section9_list=[
                            SdsSection9(
                                sds_id=obj_in.uuid,
                                sds_product_id=0,
                                condition=section9.condition,
                                physical_condition=section9.physical_condition,
                                form=section9.form,
                                deleted_at=None,
                            )
                            for section9 in p.sds_section9_list
                        ],
                        sds_section9_flash_point_list=[
                            SdsSection9FlashPoint(
                                sds_id=obj_in.uuid,
                                unit_id=flash_point.unit_id,
                                flash_point_min=flash_point.flash_point_min,
                                flash_point_max=flash_point.flash_point_max,
                                flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                                measurement_method=flash_point.measurement_method,  # noqa E501
                            )
                            for flash_point in p.sds_section9_flash_point_list
                        ],
                        sds_section9_boiling_point_list=[
                            SdsSection9BoilingPoint(
                                sds_id=obj_in.uuid,
                                unit_id=boiling_point.unit_id,  # noqa E501
                                boiling_point_min=boiling_point.boiling_point_min,  # noqa E501
                                boiling_point_max=boiling_point.boiling_point_max,  # noqa E501
                                boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                                measurement_method=boiling_point.measurement_method,  # noqa E501
                            )
                            for boiling_point in p.sds_section9_boiling_point_list  # noqa E501
                        ],
                    )
                    for p in obj_in.sds_products
                ],
                sds_section8_list=[
                    SdsSection8(
                        sds_id=obj_in.uuid, skin_protection=section8.skin_protection,  # noqa E501
                    )
                    for section8 in obj_in.sds_section8_list
                ],
                sds_section14=SdsSection14(
                    sds_id=obj_in.uuid,
                    un_number="|".join(obj_in.sds_section14.un_number_list),
                    un_number_list=obj_in.sds_section14.un_number_list,
                    deleted_at=None,
                ),
                sds_type=SdsType(
                    sds_id=obj_in.uuid,
                    language_id=LanguageId.JA,
                    fee=0,
                    is_embedded=False,
                    deleted_at=None,
                ),
                sds_section_updated_by_ai=SdsSectionUpdatedByAi(
                    sds_id=obj_in.uuid,
                    is_updated_section0=False,
                    is_updated_product=False,
                    is_updated_section1=False,
                    is_updated_section2_ghs=False,
                    is_updated_section2_label=False,
                    is_updated_section3=False,
                    is_updated_section8=False,
                    is_updated_section8_acgih=False,
                    is_updated_section8_jsoh=False,
                    is_updated_section8_dnel_dmel=False,
                    is_updated_section9=False,
                    is_updated_section14=False,
                    is_updated_section15=False,
                    deleted_at=None,
                ),
            )
            for obj_in in list_obj_in
        ]

        db.add_all(list_db_obj)
        db.flush()
        return list_db_obj

    def update_sds_status_id(
        self, db: Session, *, sds_id: str, obj_in: SdsUpdateStatusId,
    ) -> Optional[Sds]:
        sds: Optional[Sds] = (
            db.query(Sds)
            .filter(Sds.uuid == sds_id)
            .filter(Sds.deleted_at.is_(None))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.assistant_log_cannot_analysis))
            .options(noload(Sds.assistant_log_cross_checks))
            .first()
        )

        sds.status_id = obj_in.status_id

        db.flush()

        return sds

    def updateDeletedAtBulk(
        self, db: Session, *, uuid_list: list[str], deleted_at: datetime.datetime,  # noqa E501
    ) -> List[Sds]:
        sdses: List[Sds] = (
            db.query(Sds)
            .filter(Sds.uuid.in_(uuid_list))
            .filter(Sds.deleted_at.is_(None))
            .options(
                joinedload(Sds.sds_products)
                .options(joinedload(SdsProduct.sds_section2_label))
                .options(
                    subqueryload(SdsProduct.sds_section2_list).options(
                        subqueryload(SdsSection2.sds_section2_hazard_list)
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section3).options(
                        subqueryload(SdsSection3.material_list).options(
                            subqueryload(SdsSection3Material.cas_list)
                        ),
                        subqueryload(SdsSection3.impurity_list).options(
                            subqueryload(SdsSection3ImpurityMaterial.cas_list)
                        )
                    )
                )
                .options(joinedload(SdsProduct.sds_section9_list))
                .options(joinedload(SdsProduct.sds_section9_boiling_point_list))  # noqa E501
                .options(joinedload(SdsProduct.sds_section9_flash_point_list))
                .options(joinedload(SdsProduct.sds_section1_manufacturers))
                .options(joinedload(SdsProduct.sds_section1_importers))
                .options(
                    subqueryload(SdsProduct.sds_section8_acgih_list).options(
                        subqueryload(SdsSection8ACGIH.material_list).options(
                            subqueryload(SdsSection8ACGIHMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(  # noqa E501
                        subqueryload(SdsSection8DNELDMEL.material_list).options(  # noqa E501
                            subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section8_jsoh_list).options(
                        subqueryload(SdsSection8JSOH.material_list).options(
                            subqueryload(SdsSection8JSOHMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section15_list).options(
                        joinedload(SdsSection15.material_list).options(
                            joinedload(SdsSection15Material.cas_list)
                        )
                    )
                )
            )
            .options(joinedload(Sds.sds_section8_list))
            .options(joinedload(Sds.sds_section14))
            .options(joinedload(Sds.sds_section_updated_by_ai))
            .all()
        )

        for sds in sdses:
            sds.deleted_at = deleted_at
            sds.sds_section_updated_by_ai.deleted_at = deleted_at
            sds.sds_section14.deleted_at = deleted_at
            for section8 in sds.sds_section8_list:
                section8.deleted_at = deleted_at
            for sds_product in sds.sds_products:
                sds_product.deleted_at = deleted_at
                sds_product.sds_section2_label.deleted_at = deleted_at
                for section2 in sds_product.sds_section2_list:
                    section2.deleted_at = deleted_at
                    for hazard in section2.sds_section2_hazard_list:
                        hazard.deleted_at = deleted_at
                sds_product.sds_section3.deleted_at = deleted_at
                for material in sds_product.sds_section3.material_list:
                    material.deleted_at = deleted_at
                    for cas in material.cas_list:
                        cas.deleted_at = deleted_at
                for manufacturer in sds_product.sds_section1_manufacturers:
                    manufacturer.deleted_at = deleted_at
                for importer in sds_product.sds_section1_importers:
                    importer.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_acgih_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_dnel_dmel_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_jsoh_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section9 in sds_product.sds_section9_list:
                    section9.deleted_at = deleted_at
                for flash_point in sds_product.sds_section9_flash_point_list:
                    flash_point.deleted_at = deleted_at
                for boiling_point in sds_product.sds_section9_boiling_point_list:  # noqa E501
                    boiling_point.deleted_at = deleted_at
                for section15 in sds_product.sds_section15_list:
                    section15.deleted_at = deleted_at
                    for material in section15.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at

        db.flush()

        return sdses

    def delete_company_sdses(
        self, db: Session, *, company_id: str, deleted_at: datetime.datetime,
    ) -> List[Sds]:
        sdses: List[Sds] = (
            db.query(Sds)
            .filter(Sds.company_id == company_id)
            .filter(Sds.deleted_at.is_(None))
            .options(
                joinedload(Sds.sds_products)
                .options(joinedload(SdsProduct.sds_section2_label))
                .options(
                    subqueryload(SdsProduct.sds_section2_list).options(
                        subqueryload(SdsSection2.sds_section2_hazard_list)
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section3).options(
                        subqueryload(SdsSection3.material_list).options(
                            subqueryload(SdsSection3Material.cas_list)
                        ),
                        subqueryload(SdsSection3.impurity_list).options(
                            subqueryload(SdsSection3ImpurityMaterial.cas_list)
                        )
                    )
                )
                .options(joinedload(SdsProduct.sds_section9_list))
                .options(joinedload(SdsProduct.sds_section9_flash_point_list))
                .options(joinedload(SdsProduct.sds_section9_boiling_point_list))  # noqa E501
                .options(joinedload(SdsProduct.sds_section1_manufacturers))
                .options(joinedload(SdsProduct.sds_section1_importers))
                .options(
                    subqueryload(SdsProduct.sds_section8_acgih_list).options(
                        subqueryload(SdsSection8ACGIH.material_list).options(
                            subqueryload(SdsSection8ACGIHMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(  # noqa E501
                        subqueryload(SdsSection8DNELDMEL.material_list).options(  # noqa E501
                            subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section8_jsoh_list).options(
                        subqueryload(SdsSection8JSOH.material_list).options(
                            subqueryload(SdsSection8JSOHMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section15_list).options(
                        joinedload(SdsSection15.material_list).options(
                            joinedload(SdsSection15Material.cas_list)
                        )
                    )
                )
            )
            .options(joinedload(Sds.sds_section8_list))
            .options(joinedload(Sds.sds_section14))
            .options(joinedload(Sds.sds_section_updated_by_ai))
            .all()
        )

        for sds in sdses:
            sds.deleted_at = deleted_at
            sds.sds_section_updated_by_ai.deleted_at = deleted_at
            sds.sds_section14.deleted_at = deleted_at
            for section8 in sds.sds_section8_list:
                section8.deleted_at = deleted_at
            for sds_product in sds.sds_products:
                sds_product.deleted_at = deleted_at
                sds_product.sds_section2_label.deleted_at = deleted_at
                for section2 in sds_product.sds_section2_list:
                    section2.deleted_at = deleted_at
                    for hazard in section2.sds_section2_hazard_list:
                        hazard.deleted_at = deleted_at
                sds_product.sds_section3.deleted_at = deleted_at
                for material in sds_product.sds_section3.material_list:
                    material.deleted_at = deleted_at
                    for cas in material.cas_list:
                        cas.deleted_at = deleted_at
                for manufacturer in sds_product.sds_section1_manufacturers:
                    manufacturer.deleted_at = deleted_at
                for importer in sds_product.sds_section1_importers:
                    importer.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_acgih_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_dnel_dmel_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section8 in sds_product.sds_section8_jsoh_list:
                    section8.deleted_at = deleted_at
                    for material in section8.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at
                for section9 in sds_product.sds_section9_list:
                    section9.deleted_at = deleted_at
                for flash_point in sds_product.sds_section9_flash_point_list:
                    flash_point.deleted_at = deleted_at
                for boiling_point in sds_product.sds_section9_boiling_point_list:  # noqa E501
                    boiling_point.deleted_at = deleted_at
                for section15 in sds_product.sds_section15_list:
                    section15.deleted_at = deleted_at
                    for material in section15.material_list:
                        material.deleted_at = deleted_at
                        for cas in material.cas_list:
                            cas.deleted_at = deleted_at

        db.flush()

        return sdses

    def get_assort_sdses(
            self, db: Session, specify_within_minutes: Optional[int] = None,
    ) -> List[Sds]:
        query = (
            db.query(Sds)
            .filter(Sds.status_id == StatusId.ASSORT)
            .filter(Sds.deleted_at.is_(None))
            .all()
        )

        if specify_within_minutes is not None:
            target_datetime = datetime.datetime.now(
            ) - datetime.timedelta(minutes=specify_within_minutes)
            query = db.query(Sds).filter(
                Sds.status_id == StatusId.ASSORT,
                Sds.created_at >= target_datetime,
                Sds.deleted_at.is_(None),
            ).all()

        return query

    def get_active_sdses_by_department_id(self, db: Session, company_id: str, department_id: str) -> List[Sds]:
        return (
            db.query(Sds)
            .join(SdsDepartment, and_(SdsDepartment.sds_id == Sds.uuid, SdsDepartment.department_id == department_id))
            .join(Department, Department.uuid == SdsDepartment.department_id)
            .filter(Sds.company_id == company_id)
            .filter(Sds.deleted_at.is_(None))
            .all()
        )

    def get_all_by_company_id(self, db: Session, company_id: str) -> List[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.company_id == company_id)
            .filter(Sds.deleted_at.is_(None))
            .all()
        )

    def update_company_id(self, db: Session, sds_uuid: str, company_id: str):
        sds = (
            db.query(Sds)
            .filter(Sds.uuid == sds_uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )
        sds.company_id = company_id
        db.flush()

    def _get_revision_group_uuid_to_update(self, db: Session, sds: Sds) -> Tuple[Tuple[str, ...], Optional[str]]:
        current_sds_info = db.execute(text("""
            SELECT s.id AS sds_id,
                s.uuid AS sds_uuid,
                    STRING_AGG(
                        CONCAT(sm.name, sp.name),
                        ''
                        ORDER BY CONCAT(sm.name, sp.name)
                    ) AS sorted_pairs
            FROM sds s
        LEFT JOIN sds_product sp ON s.uuid = sp.sds_id
        LEFT JOIN sds_section1_manufacturer sm ON sp.id = sm.sds_product_id
            WHERE s.company_id = :company_id
            AND s.deleted_at IS NULL
            AND sm.deleted_at IS NULL
            AND sp.deleted_at IS NULL
            AND (s.uuid = :sds_uuid)
            GROUP BY s.id, s.uuid;
        """), {
            "company_id": sds.company_id,
            "sds_uuid": sds.uuid
        }).fetchone()

        if not current_sds_info:
            return (sds.uuid,), None

        # no revisions for empty names
        sorted_pairs = current_sds_info[2]
        if sorted_pairs == "":
            return (sds.uuid,), None

        # 同じ製造元名と製品名を持ち現在のsdsを省いてcompanyIDが一致しているSDSのリストを取得してフィルタリング
        # fetch sdses with same sorted pairs
        revisions = db.execute(text("""
            WITH sds_concatenated AS (
                SELECT s.id AS id,
                    s.uuid AS uuid,
                    s.revision_group_uuid AS revision_group_uuid,
                    STRING_AGG(
                        CONCAT(sm.name, sp.name),
                        ''
                        ORDER BY CONCAT(sm.name, sp.name)
                    ) AS concatenated_pairs
                FROM sds s
                LEFT JOIN sds_product sp ON s.uuid = sp.sds_id
                LEFT JOIN sds_section1_manufacturer sm ON sp.id = sm.sds_product_id
                WHERE s.company_id = :company_id
                AND s.deleted_at IS NULL
                AND sm.deleted_at IS NULL
                AND sp.deleted_at IS NULL
                AND s.uuid != :sds_uuid
                GROUP BY s.id, s.uuid
            ),
            normalized_sds AS (
                SELECT id, uuid, revision_group_uuid,
                    normalize(
                        REPLACE(
                            REPLACE(
                                TRANSLATE(
                                    REGEXP_REPLACE(:sorted_pairs, '\s+', '', 'g'),
                                    'ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅰⅱⅲⅳⅴⅵⅶⅷⅸ',
                                    '123456789123456789'
                                ),
                                'Ⅹ', '10'),
                            'ⅹ', '10'
                        ),
                        NFKC
                    ) AS normalized_pairs
                FROM sds_concatenated
            )
            SELECT id, uuid, revision_group_uuid
            FROM normalized_sds
            WHERE normalized_pairs = normalize(
                REPLACE(
                    REPLACE(
                        TRANSLATE(
                            REGEXP_REPLACE(:sorted_pairs, '\s+', '', 'g'),
                            'ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅰⅱⅲⅳⅴⅵⅶⅷⅸ',
                            '123456789123456789'
                        ),
                        'Ⅹ', '10'),
                    'ⅹ', '10'
                ),
                NFKC
            );
        """), {
            "sds_uuid": sds.uuid,
            "company_id": sds.company_id,
            "sorted_pairs": sorted_pairs
        }).fetchall()

        # no related sds
        if len(revisions) == 0:
            return (sds.uuid,), None

        grouped_revisions: dict[str, list[dict[str, str]]] = {}
        for revision in revisions:
            revision_uuid = revision[2]
            if revision_uuid not in grouped_revisions:
                grouped_revisions[revision_uuid] = []
            grouped_revisions[revision_uuid].append({
                "id": revision[0],
                "uuid": revision[1],
                "revision_group_uuid": revision[2],
            })

        for_update_revision_group_uuid = None
        to_update_sds_uuids = (sds.uuid,)

        if len(grouped_revisions) == 1:  # ideal result, only one group exists
            first_revision_group_uuid, first_grouped_revisions = next(iter(grouped_revisions.items()))
            if first_revision_group_uuid is not None:
                # existing group already has revision_group_uuid assigned
                for_update_revision_group_uuid = first_revision_group_uuid
            else:
                # existing group doesn't have revision_group_uuid assigned
                for_update_revision_group_uuid = str(uuid.uuid4())
                # also update existing related sdses
                to_update_sds_uuids = tuple(sds["uuid"] for sds in first_grouped_revisions) + to_update_sds_uuids
        else:
            # If multiple groups exist, pick the first non-empty revision_group_uuid
            # TODO check spec, what to do when this happens
            # TODO: temporary result need to check spec
            not_none_revision_group_uuids = [uuid for uuid in grouped_revisions.keys() if uuid is not None]
            for_update_revision_group_uuid = not_none_revision_group_uuids[0]

        return to_update_sds_uuids, for_update_revision_group_uuid

    def _copy_related_items(
        self,
        db: Session,
        model: Type[Union[
            SdsAssignee,
            SdsDepartment,
            SdsTag
        ]],
        model_key: str,
        source_items: List,
        item_key: str,
        create_item_fn: Callable,
        target_sds_id: str,
    ) -> None:
        existing_ids = {
            value for (value,) in db.query(getattr(model, model_key))
            .filter(getattr(model, "sds_id") == target_sds_id)
            .all()
        }

        db.add_all([
            create_item_fn(item)
            for item in source_items
            if getattr(item, item_key) not in existing_ids  # filter existing to prevent duplicate error
        ])

    def apply_revision_copy_fields(self, db: Session, company_id: str, target_sds: Sds) -> None:
        company = db.query(Company).filter(Company.uuid == company_id).first()
        db.refresh(target_sds)
        if not company or target_sds.revision_group_uuid is None:
            return None

        latest_revised_at = (
            db.query(func.max(Sds.revised_at))
            .filter(Sds.revision_group_uuid == target_sds.revision_group_uuid)
            .filter(Sds.revision_group_uuid.isnot(None))
            .filter(Sds.company_id == company.uuid)
            .filter(Sds.uuid != target_sds.uuid)
            .filter(Sds.revised_at.isnot(None))
            .filter(Sds.deleted_at.is_(None))
            .scalar()
        )

        latest_revisions = (
            db.query(Sds)
            .filter(Sds.revision_group_uuid == target_sds.revision_group_uuid)
            .filter(Sds.revision_group_uuid.isnot(None))
            .filter(Sds.company_id == company.uuid)
            .filter(Sds.uuid != target_sds.uuid)
            .filter(Sds.revised_at == latest_revised_at)
            .filter(Sds.deleted_at.is_(None))
            .options(
                subqueryload(Sds.sds_assignees),
                subqueryload(Sds.tags),
                subqueryload(Sds.departments),
            )
            .populate_existing()
            .all()
        )

        if not latest_revisions or len(latest_revisions) == 0:
            return None

        copy_fields = company.sds_revision_copy_fields or {}

        for latest_revision in latest_revisions:
            if copy_fields.get("note"):
                # WARNING there will be dupplicates when triggered twice
                if latest_revision.note:
                    target_sds.note = (
                        f"{target_sds.note}\n\n" if target_sds.note else ""
                    ) + (
                        f"{latest_revision.name} の備考欄からコピー\n{latest_revision.note}"
                    )

            if copy_fields.get("product_code_list"):
                target_sds.product_code_list = list(
                    (
                        set(target_sds.product_code_list or []) |
                        set(latest_revision.product_code_list or [])
                    )
                )

            if copy_fields.get("departments"):
                self._copy_related_items(
                    db,
                    model=SdsDepartment,
                    model_key="department_id",
                    source_items=latest_revision.departments,  # [Departments] not [SdsDepartments]
                    item_key="uuid",
                    create_item_fn=lambda source_department: SdsDepartment(
                        sds_id=target_sds.uuid,
                        department_id=source_department.uuid
                    ),
                    target_sds_id=target_sds.uuid
                )

            if copy_fields.get("tags"):
                self._copy_related_items(
                    db,
                    model=SdsTag,
                    model_key="tag_id",
                    source_items=latest_revision.tags,  # [Tags] not [SdsTags]
                    item_key="id",  # Tag.id not SdsTag.tag_id
                    create_item_fn=lambda source_tag: SdsTag(
                        sds_id=target_sds.uuid,
                        tag_id=source_tag.id,
                        company_id=latest_revision.company_id
                    ),
                    target_sds_id=target_sds.uuid
                )

            if copy_fields.get("sds_assignees"):
                self._copy_related_items(
                    db,
                    model=SdsAssignee,
                    model_key="user_id",
                    source_items=latest_revision.sds_assignees,  # [SdsAssignees]
                    item_key="user_id",
                    create_item_fn=lambda source_sds_assignee: SdsAssignee(
                        sds_id=target_sds.uuid,
                        user_id=source_sds_assignee.user_id
                    ),
                    target_sds_id=target_sds.uuid
                )

            db.flush()

        db.flush()

    # to be called when new SDS is updated and extracted to define revision_group_uuid
    def update_revision_group_uuid(self, db: Session, sds_uuid: str) -> Optional[None]:
        current_sds = (
            db.query(Sds)
            .filter(Sds.uuid == sds_uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )
        if not current_sds:
            return None

        sds_uuids, revision_group_uuid = self._get_revision_group_uuid_to_update(db=db, sds=current_sds)

        if revision_group_uuid is not None or current_sds.revision_group_uuid is not None:
            db.query(Sds).filter(
                Sds.uuid.in_(sds_uuids)
            ).update(
                {
                    Sds.revision_group_uuid: revision_group_uuid
                },
                synchronize_session=False
            )
            db.flush()


sds = CRUDSds(Sds)
