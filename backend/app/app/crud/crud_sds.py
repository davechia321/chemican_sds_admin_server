import copy
import datetime
from typing import List, Optional

from app.constant.enum import LanguageId, StatusId
from app.crud.base import CRUDBase
from app.libs.query import generateRegex
from app.models import (AssistantLog, AssistantLogCrossCheck, Company, Sds,
                        SdsProduct, SdsSection1Importer,
                        SdsSection1Manufacturer, SdsSection2Ghs,
                        SdsSection2GhsReproductiveToxicity,
                        SdsSection2GhsToxicityRepeatedExposure,
                        SdsSection2GhsToxicitySingleExposure, SdsSection2Label,
                        SdsSection3, SdsSection3Cas, SdsSection3Material,
                        SdsSection8, SdsSection8ACGIH, SdsSection8ACGIHCas,
                        SdsSection8ACGIHMaterial, SdsSection8DNELDMEL,
                        SdsSection8DNELDMELCas, SdsSection8DNELDMELMaterial,
                        SdsSection8JSOH, SdsSection8JSOHCas,
                        SdsSection8JSOHMaterial, SdsSection9,
                        SdsSection9BoilingPoint, SdsSection9FlashPoint,
                        SdsSection14, SdsSection15, SdsSection15Cas,
                        SdsSection15Material, SdsType, User, MLaw, MRegulation)
from app.schemas.sds import SdsCreate, SdsUpdate
from sqlalchemy import func, or_
from sqlalchemy.orm import Session, joinedload, noload, subqueryload
from sqlalchemy.sql.expression import case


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
        has_assistant_cannot_assort: bool = False,
        has_user_reanalysis_comment: bool = False,
        has_sds_type: bool = False,
        is_order_by_desc: bool = False,
    ) -> Optional[Sds]:
        query = (db.query(Sds)
                 .options(joinedload(Sds.created_user))
                 .options(joinedload(Sds.updated_user))
                 .options(joinedload(Sds.dynamic_list_result))
                 .filter(Sds.uuid == uuid).filter(Sds.deleted_at.is_(None)))

        if has_assistant_log is True:
            query = query.options(
                subqueryload(Sds.assistant_logs).options(
                    subqueryload(AssistantLog.user).load_only(
                        User.uuid,
                        User.email,
                        User.last_name,
                        User.first_name,
                        User.middle_name,
                    )
                )
            )

        if has_assistant_log_cross_check is True:
            query = query.options(
                subqueryload(Sds.assistant_log_cross_checks).options(
                    subqueryload(AssistantLogCrossCheck.user).load_only(
                        User.uuid,
                        User.email,
                        User.last_name,
                        User.first_name,
                        User.middle_name,
                    )
                )
            )
        if has_assistant_cannot_assort is True:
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
                    subqueryload(Sds.sds_products, SdsProduct.sds_section2_ghs)
                )
                .options(subqueryload(Sds.sds_products, SdsProduct.sds_section2_label))
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_reproductive_toxicities,
                    )
                )
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures,
                    )
                )
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_toxicity_single_exposures,
                    )
                )
            )
        if has_section3 is True:
            query = query.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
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
                subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(
                    subqueryload(SdsSection15.material_list).options(
                        subqueryload(SdsSection15Material.cas_list)
                    )
                )
            )
        if has_user_reanalysis_comment is True:
            query = query.options(subqueryload(Sds.user_reanalysis_comment))
        if has_sds_type is True:
            query = query.options(subqueryload(Sds.sds_type))

        sds = query.first()

        sds.sds_products.sort(key=lambda x: x.id, reverse=is_order_by_desc)
        sds.sds_section8_list.sort(
            key=lambda x: x.id, reverse=is_order_by_desc)
        for product in sds.sds_products:
            product.sds_section1_importers.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section1_manufacturers.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section2_ghs_reproductive_toxicities.sort(
                key=lambda x: x.id, reverse=is_order_by_desc
            )
            product.sds_section2_ghs_toxicity_repeated_exposures.sort(
                key=lambda x: x.id, reverse=is_order_by_desc
            )
            product.sds_section2_ghs_toxicity_single_exposures.sort(
                key=lambda x: x.id, reverse=is_order_by_desc
            )
            product.sds_section3.material_list.sort(
                key=lambda x: x.material_name, reverse=is_order_by_desc)
            for material in product.sds_section3.material_list:
                material.cas_list.sort(
                    key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section8_acgih_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            for acgih in product.sds_section8_acgih_list:
                acgih.material_list.sort(
                    key=lambda x: x.id, reverse=is_order_by_desc)
                for material in acgih.material_list:
                    material.cas_list.sort(
                        key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section8_jsoh_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            for jsoh in product.sds_section8_jsoh_list:
                jsoh.material_list.sort(
                    key=lambda x: x.id, reverse=is_order_by_desc)
                for material in jsoh.material_list:
                    material.cas_list.sort(
                        key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section8_dnel_dmel_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            for dnel_dmel in product.sds_section8_dnel_dmel_list:
                dnel_dmel.material_list.sort(
                    key=lambda x: x.id, reverse=is_order_by_desc)
                for material in dnel_dmel.material_list:
                    material.cas_list.sort(
                        key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section9_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section9_flash_point_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section9_boiling_point_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            product.sds_section15_list.sort(
                key=lambda x: x.id, reverse=is_order_by_desc)
            for section15 in product.sds_section15_list:
                section15.material_list.sort(
                    key=lambda x: x.id, reverse=is_order_by_desc)
                for material in section15.material_list:
                    material.cas_list.sort(
                        key=lambda x: x.id, reverse=is_order_by_desc)

        return sds

    def get_uuid_by_keywords(
            self,
            db: Session,
            *,
            keyword_list: List[str],
    ):
        common_uuid_list = set()
        for i, keyword in enumerate(keyword_list):
            sds_uuid_list = set()

            sds_list_from_sds = db.query(Sds).filter((func.lower(Sds.name)).regexp_match(generateRegex(keyword))).all()
            for sds in sds_list_from_sds:
                sds_uuid_list.add(sds.uuid)

            sds_list_from_sds_product = db.query(SdsProduct.sds_id).filter(func.lower(SdsProduct.name).regexp_match(generateRegex(keyword))).all()  # noqa
            for product in sds_list_from_sds_product:
                sds_uuid_list.add(product.sds_id)

            sds_list_from_material = db.query(SdsSection3Material.sds_id).filter(func.lower(SdsSection3Material.material_name).regexp_match(generateRegex(keyword))).all()  # noqa
            for material in sds_list_from_material:
                sds_uuid_list.add(material.sds_id)

            sds_list_cas = db.query(SdsSection3Cas.sds_id).filter(func.lower(SdsSection3Cas.cas_number).regexp_match(generateRegex(keyword))).all()  # noqa
            for cas in sds_list_cas:
                sds_uuid_list.add(cas.sds_id)

            law_id_row_list = db.query(MLaw.id).filter(func.lower(MLaw.name).regexp_match(generateRegex(keyword))).all()
            law_ids = set(x.id for x in law_id_row_list)
            regulation_id_row_list = (db.query(MRegulation.id)
                                      .filter(func.lower(MRegulation.name).regexp_match(generateRegex(keyword))).all())
            regulation_ids = set(x.id for x in regulation_id_row_list)
            sds_list_from_section15 = (db.query(SdsSection15.sds_id)
                                       .filter(or_(SdsSection15.law_id.in_(law_ids),
                                                   SdsSection15.regulation1_id.in_(regulation_ids),
                                                   SdsSection15.regulation2_id.in_(regulation_ids),
                                                   SdsSection15.regulation3_id.in_(regulation_ids),
                                                   SdsSection15.regulation4_id.in_(regulation_ids),
                                                   SdsSection15.regulation5_id.in_(regulation_ids)))
                                       .all())
            for item in sds_list_from_section15:
                sds_uuid_list.add(item.sds_id)

            if i == 0:
                common_uuid_list |= sds_uuid_list
            else:
                common_uuid_list &= sds_uuid_list
        return common_uuid_list


    def get_sdses(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
        keywordList: List[str] = [],
        company_id: str = "",
        status_id_list: list[int] = StatusId.to_list(),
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
        has_assistant_cannot_assort: bool = False,
        has_user_reanalysis_comment: bool = False,
        has_sds_type: bool = False,
    ) -> List[Sds]:
        # 検索条件に合致するSDSのUUIDを取得する
        commonUuidList = self.get_uuid_by_keywords(db, keyword_list=keywordList)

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
        if len(keywordList) > 0:
            subquery = subquery.filter(Sds.uuid.in_(commonUuidList))

        if company_id != "":
            subquery = subquery.filter(Sds.company_id == company_id)

        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))
        subquery = subquery.order_by(
            case([(Company.plan_id == 0, 1)], else_=2,),
            Sds.created_at.asc(),
            Sds.id.asc(),
        ).all()
        id_list = [x.uuid for x in subquery[skip: skip + limit]]
        db.commit()

        getQuery = (db.query(Sds)
                    .join(Sds.company)
                    .options(joinedload(Sds.created_user))
                    .options(joinedload(Sds.updated_user))
                    .filter(Sds.uuid.in_(id_list)))
        if has_assistant_log is True:
            getQuery = getQuery.options(
                subqueryload(Sds.assistant_logs).options(
                    subqueryload(AssistantLog.user).load_only(
                        User.uuid,
                        User.email,
                        User.last_name,
                        User.first_name,
                        User.middle_name,
                    )
                )
            )

        if has_assistant_log_cross_check is True:
            getQuery = getQuery.options(
                subqueryload(Sds.assistant_log_cross_checks).options(
                    subqueryload(AssistantLogCrossCheck.user).load_only(
                        User.uuid,
                        User.email,
                        User.last_name,
                        User.first_name,
                        User.middle_name,
                    )
                )
            )
        if has_assistant_cannot_assort is True:
            getQuery = getQuery.options(subqueryload(
                Sds.assistant_log_cannot_analysis))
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
                    subqueryload(Sds.sds_products, SdsProduct.sds_section2_ghs)
                )
                .options(subqueryload(Sds.sds_products, SdsProduct.sds_section2_label))
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_reproductive_toxicities,
                    )
                )
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures,
                    )
                )
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_ghs_toxicity_single_exposures,
                    )
                )
            )
        if has_section3 is True:
            getQuery = getQuery.options(
                subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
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
                subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(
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
        sdses = getQuery.order_by(
            case([(Company.plan_id == 0, 1)], else_=2,),
            Sds.created_at.asc(),
            Sds.id.asc(),
        ).all()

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
        company_id: str = "",
        keywordList: List[str] = [],
        show_deleted_sds: bool = False,
    ) -> int:
        # 検索条件に合致するSDSのUUIDを取得する
        commonUuidList = self.get_uuid_by_keywords(db, keyword_list=keywordList)

        subquery = (
            db.query(Sds)
            .options(noload(Sds.assistant_log_cross_checks))
            .options(noload(Sds.assistant_logs))
            .options(noload(Sds.sds_products))
            .options(noload(Sds.sds_section8_list))
            .options(noload(Sds.sds_section14))
            .filter(Sds.status_id.in_(status_id_list))
        )
        if len(keywordList) > 0:
            subquery = subquery.filter(Sds.uuid.in_(commonUuidList))
        if company_id != "":
            subquery = subquery.filter(Sds.company_id == company_id)
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))
        return subquery.group_by(Sds).count()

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
            created_department=obj_in.created_department,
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
                    sds_section2_ghs=SdsSection2Ghs(
                        sds_id=p.sds_section2_ghs.sds_id,
                        sds_product_id=None,
                        explosives=p.sds_section2_ghs.explosives,
                        flammable_gases=p.sds_section2_ghs.flammable_gases,
                        aerosols=p.sds_section2_ghs.aerosols,
                        oxidizing_gases=p.sds_section2_ghs.oxidizing_gases,
                        gases_under_pressure=p.sds_section2_ghs.gases_under_pressure,
                        flammable_liquids=p.sds_section2_ghs.flammable_liquids,
                        flammable_solids=p.sds_section2_ghs.flammable_solids,
                        self_reactive=p.sds_section2_ghs.self_reactive,
                        pyrophoric_liquids=p.sds_section2_ghs.pyrophoric_liquids,
                        pyrophoric_solids=p.sds_section2_ghs.pyrophoric_solids,
                        self_heating=p.sds_section2_ghs.self_heating,
                        substances_and_mixtures=p.sds_section2_ghs.substances_and_mixtures,
                        oxidizing_liquids=p.sds_section2_ghs.oxidizing_liquids,
                        oxidizing_solids=p.sds_section2_ghs.oxidizing_solids,
                        organic_peroxides=p.sds_section2_ghs.organic_peroxides,
                        corrosive_to_metals=p.sds_section2_ghs.corrosive_to_metals,
                        desensitized_explosives=p.sds_section2_ghs.desensitized_explosives,
                        acute_toxicity_oral=p.sds_section2_ghs.acute_toxicity_oral,
                        acute_toxicity_dermal=p.sds_section2_ghs.acute_toxicity_dermal,
                        acute_toxicity_inhalation_gases=p.sds_section2_ghs.acute_toxicity_inhalation_gases,
                        acute_toxicity_inhalation_vapours=p.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                        acute_toxicity_inhalation_dusts=p.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                        acute_toxicity_inhalation_mists=p.sds_section2_ghs.acute_toxicity_inhalation_mists,
                        skin_corrosion_irritation=p.sds_section2_ghs.skin_corrosion_irritation,
                        serious_eye_damage_irritation=p.sds_section2_ghs.serious_eye_damage_irritation,
                        respiratory_sensitization=p.sds_section2_ghs.respiratory_sensitization,
                        skin_sensitization=p.sds_section2_ghs.skin_sensitization,
                        germ_cell_mutagenicity=p.sds_section2_ghs.germ_cell_mutagenicity,
                        carcinogenicity=p.sds_section2_ghs.carcinogenicity,
                        aspiration_hazard=p.sds_section2_ghs.aspiration_hazard,
                        hazardous_to_the_aquatic_environment_acute=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                        hazardous_to_the_aquatic_environment_long_term=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                        hazardous_to_the_ozone_layer=p.sds_section2_ghs.hazardous_to_the_ozone_layer,
                        deleted_at=None,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[
                        SdsSection2GhsReproductiveToxicity(
                            text=t.text, sds_id=p.sds_id, sds_product_id=None
                        )
                        for t in p.sds_section2_ghs_reproductive_toxicities
                    ],
                    sds_section2_ghs_toxicity_single_exposures=[
                        SdsSection2GhsToxicitySingleExposure(
                            text=t.text, sds_id=p.sds_id, sds_product_id=None
                        )
                        for t in p.sds_section2_ghs_toxicity_single_exposures
                    ],
                    sds_section2_ghs_toxicity_repeated_exposures=[
                        SdsSection2GhsToxicityRepeatedExposure(
                            text=t.text, sds_id=p.sds_id, sds_product_id=None
                        )
                        for t in p.sds_section2_ghs_toxicity_repeated_exposures
                    ],
                    sds_section3=SdsSection3(
                        sds_id=obj_in.uuid,
                        composition_id=p.sds_section3.composition_id,
                        sds_product_id=0,
                        material_list=[
                            SdsSection3Material(
                                sds_id=obj_in.uuid,
                                sds_section3_id=ss3.sds_section3_id,
                                material_name=ss3.material_name,
                                concentration=ss3.concentration,
                                encs_number=ss3.encs_number,
                                ishl_number=ss3.ishl_number,
                                concentration_inequality_sign=ss3.concentration_inequality_sign,
                                concentration_unit=ss3.concentration_unit,
                                concentration_min=ss3.concentration_min,
                                concentration_max=ss3.concentration_max,
                                cas_list=[
                                    SdsSection3Cas(
                                        sds_id=obj_in.uuid,
                                        sds_section3_material_id=0,
                                        cas_number=c.cas_number,
                                        deleted_at=None,
                                    )
                                    for c in ss3.cas_list
                                ],
                            )
                            for ss3 in p.sds_section3.material_list
                        ],
                    ),
                    sds_section1_importers=[
                        SdsSection1Importer(
                            sds_id=obj_in.uuid,
                            sds_product_id=0,
                            name=ssi.name,
                            address=ssi.address,
                            phone=ssi.phone,
                            email=ssi.email,
                            deleted_at=None,
                        )
                        for ssi in p.sds_section1_importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1Manufacturer(
                            sds_id=obj_in.uuid,
                            sds_product_id=0,
                            name=ssm.name,
                            address=ssm.address,
                            phone=ssm.phone,
                            email=ssm.email,
                            deleted_at=None,
                        )
                        for ssm in p.sds_section1_manufacturers
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOH(
                            sds_id=obj_in.uuid,
                            sds_product_id=None,
                            category_concentration_id=section8.category_concentration_id,
                            category_dust_id=section8.category_dust_id,
                            category_dust_respirable_id=section8.category_dust_respirable_id,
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
                                    sds_section8_jsoh_id=None,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCas(
                                            sds_id=obj_in.uuid,
                                            sds_section8_jsoh_material_id=None,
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
                            sds_product_id=None,
                            category_user_id=section8.category_user_id,
                            category_term_id=section8.category_term_id,
                            category_dust_route_id=section8.category_dust_route_id,
                            category_measurement_id=section8.category_measurement_id,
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
                                    sds_section8_dnel_dmel_id=None,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCas(
                                            sds_id=obj_in.uuid,
                                            sds_section8_dnel_dmel_material_id=None,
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
                            sds_product_id=None,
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
                                    sds_section8_acgih_id=None,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCas(
                                            sds_id=obj_in.uuid,
                                            sds_section8_acgih_material_id=None,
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
                            flash_point=section9.flash_point,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                            measurement_method=section9.measurement_method,
                            deleted_at=None,
                        )
                        for section9 in p.sds_section9_list
                    ],
                    sds_section9_flash_point_list=[
                        SdsSection9FlashPoint(
                            sds_product_id=0,
                            sds_id=obj_in.uuid,
                            flash_point=flash_point.flash_point,
                            flash_point_unit=flash_point.flash_point_unit,
                            flash_point_min=flash_point.flash_point_min,
                            flash_point_max=flash_point.flash_point_max,
                            flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                            measurement_method=flash_point.measurement_method,
                            deleted_at=None,
                        )
                        for flash_point in p.sds_section9_flash_point_list
                    ],
                    sds_section9_boiling_point_list=[
                        SdsSection9BoilingPoint(
                            sds_product_id=0,
                            sds_id=obj_in.uuid,
                            boiling_point=boiling_point.boiling_point,
                            boiling_point_unit=boiling_point.boiling_point_unit,
                            boiling_point_min=boiling_point.boiling_point_min,
                            boiling_point_max=boiling_point.boiling_point_max,
                            boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
                            measurement_method=boiling_point.measurement_method,
                            deleted_at=None,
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
                            applicable=section15.applicable,
                            material_list=[
                                SdsSection15Material(
                                    sds_id=obj_in.uuid,
                                    sds_section15_id=None,
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection15Cas(
                                            sds_id=obj_in.uuid,
                                            sds_section15_material_id=None,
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
                    sds_id=obj_in.uuid, skin_protection=section8.skin_protection,
                )
                for section8 in obj_in.sds_section8_list
            ],
            sds_section14=SdsSection14(
                sds_id=obj_in.uuid,
                un_number=obj_in.sds_section14.un_number,
                deleted_at=None,
            ),
            sds_type=SdsType(
                sds_id=obj_in.uuid,
                language_id=LanguageId.JA,
                fee=0,
                is_embedded=False,
                deleted_at=None,
            ),
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def create_bulk(self, db: Session, *, list_obj_in: list[SdsCreate]) -> list[Sds]:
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
                created_department=obj_in.created_department,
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
                        sds_section2_ghs=SdsSection2Ghs(
                            sds_id=p.sds_section2_ghs.sds_id,
                            sds_product_id=None,
                            explosives=p.sds_section2_ghs.explosives,
                            flammable_gases=p.sds_section2_ghs.flammable_gases,
                            aerosols=p.sds_section2_ghs.aerosols,
                            oxidizing_gases=p.sds_section2_ghs.oxidizing_gases,
                            gases_under_pressure=p.sds_section2_ghs.gases_under_pressure,
                            flammable_liquids=p.sds_section2_ghs.flammable_liquids,
                            flammable_solids=p.sds_section2_ghs.flammable_solids,
                            self_reactive=p.sds_section2_ghs.self_reactive,
                            pyrophoric_liquids=p.sds_section2_ghs.pyrophoric_liquids,
                            pyrophoric_solids=p.sds_section2_ghs.pyrophoric_solids,
                            self_heating=p.sds_section2_ghs.self_heating,
                            substances_and_mixtures=p.sds_section2_ghs.substances_and_mixtures,
                            oxidizing_liquids=p.sds_section2_ghs.oxidizing_liquids,
                            oxidizing_solids=p.sds_section2_ghs.oxidizing_solids,
                            organic_peroxides=p.sds_section2_ghs.organic_peroxides,
                            corrosive_to_metals=p.sds_section2_ghs.corrosive_to_metals,
                            desensitized_explosives=p.sds_section2_ghs.desensitized_explosives,
                            acute_toxicity_oral=p.sds_section2_ghs.acute_toxicity_oral,
                            acute_toxicity_dermal=p.sds_section2_ghs.acute_toxicity_dermal,
                            acute_toxicity_inhalation_gases=p.sds_section2_ghs.acute_toxicity_inhalation_gases,
                            acute_toxicity_inhalation_vapours=p.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                            acute_toxicity_inhalation_dusts=p.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                            acute_toxicity_inhalation_mists=p.sds_section2_ghs.acute_toxicity_inhalation_mists,
                            skin_corrosion_irritation=p.sds_section2_ghs.skin_corrosion_irritation,
                            serious_eye_damage_irritation=p.sds_section2_ghs.serious_eye_damage_irritation,
                            respiratory_sensitization=p.sds_section2_ghs.respiratory_sensitization,
                            skin_sensitization=p.sds_section2_ghs.skin_sensitization,
                            germ_cell_mutagenicity=p.sds_section2_ghs.germ_cell_mutagenicity,
                            carcinogenicity=p.sds_section2_ghs.carcinogenicity,
                            aspiration_hazard=p.sds_section2_ghs.aspiration_hazard,
                            hazardous_to_the_aquatic_environment_acute=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa E501
                            hazardous_to_the_aquatic_environment_long_term=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa E501
                            hazardous_to_the_ozone_layer=p.sds_section2_ghs.hazardous_to_the_ozone_layer,
                            deleted_at=None,
                        ),
                        sds_section2_ghs_reproductive_toxicities=[
                            SdsSection2GhsReproductiveToxicity(
                                text=t.text, sds_id=p.sds_id, sds_product_id=None
                            )
                            for t in p.sds_section2_ghs_reproductive_toxicities
                        ],
                        sds_section2_ghs_toxicity_single_exposures=[
                            SdsSection2GhsToxicitySingleExposure(
                                text=t.text, sds_id=p.sds_id, sds_product_id=None
                            )
                            for t in p.sds_section2_ghs_toxicity_single_exposures
                        ],
                        sds_section2_ghs_toxicity_repeated_exposures=[
                            SdsSection2GhsToxicityRepeatedExposure(
                                text=t.text, sds_id=p.sds_id, sds_product_id=None
                            )
                            for t in p.sds_section2_ghs_toxicity_repeated_exposures
                        ],
                        sds_section3=SdsSection3(
                            sds_id=obj_in.uuid,
                            composition_id=p.sds_section3.composition_id,
                            sds_product_id=0,
                            material_list=[
                                SdsSection3Material(
                                    sds_id=obj_in.uuid,
                                    sds_section3_id=ss3.sds_section3_id,
                                    material_name=ss3.material_name,
                                    concentration=ss3.concentration,
                                    encs_number=ss3.encs_number,
                                    ishl_number=ss3.ishl_number,
                                    concentration_inequality_sign=ss3.concentration_inequality_sign,
                                    concentration_unit=ss3.concentration_unit,
                                    concentration_min=ss3.concentration_min,
                                    concentration_max=ss3.concentration_max,
                                    cas_list=[
                                        SdsSection3Cas(
                                            sds_id=obj_in.uuid,
                                            sds_section3_material_id=0,
                                            cas_number=c.cas_number,
                                            deleted_at=None,
                                        )
                                        for c in ss3.cas_list
                                    ],
                                )
                                for ss3 in p.sds_section3.material_list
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
                                applicable=section15.applicable,
                                material_list=[
                                    SdsSection15Material(
                                        sds_id=obj_in.uuid,
                                        sds_section15_id=None,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection15Cas(
                                                sds_id=obj_in.uuid,
                                                sds_section15_material_id=None,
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
                                sds_product_id=0,
                                name=ssi.name,
                                address=ssi.address,
                                phone=ssi.phone,
                                email=ssi.email,
                                deleted_at=None,
                            )
                            for ssi in p.sds_section1_importers
                        ],
                        sds_section1_manufacturers=[
                            SdsSection1Manufacturer(
                                sds_id=obj_in.uuid,
                                sds_product_id=0,
                                name=ssm.name,
                                address=ssm.address,
                                phone=ssm.phone,
                                email=ssm.email,
                                deleted_at=None,
                            )
                            for ssm in p.sds_section1_manufacturers
                        ],
                        sds_section8_jsoh_list=[
                            SdsSection8JSOH(
                                sds_id=obj_in.uuid,
                                sds_product_id=None,
                                category_concentration_id=section8.category_concentration_id,
                                category_dust_id=section8.category_dust_id,
                                category_dust_respirable_id=section8.category_dust_respirable_id,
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
                                        sds_section8_jsoh_id=None,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8JSOHCas(
                                                sds_id=obj_in.uuid,
                                                sds_section8_jsoh_material_id=None,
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
                                sds_product_id=None,
                                category_user_id=section8.category_user_id,
                                category_term_id=section8.category_term_id,
                                category_dust_route_id=section8.category_dust_route_id,
                                category_measurement_id=section8.category_measurement_id,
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
                                        sds_section8_dnel_dmel_id=None,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8DNELDMELCas(
                                                sds_id=obj_in.uuid,
                                                sds_section8_dnel_dmel_material_id=None,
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
                                sds_product_id=None,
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
                                        sds_section8_acgih_id=None,
                                        material_name=material.material_name,
                                        cas_list=[
                                            SdsSection8ACGIHCas(
                                                sds_id=obj_in.uuid,
                                                sds_section8_acgih_material_id=None,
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
                                flash_point=section9.flash_point,
                                physical_condition=section9.physical_condition,
                                form=section9.form,
                                measurement_method=section9.measurement_method,
                                deleted_at=None,
                            )
                            for section9 in p.sds_section9_list
                        ],
                        sds_section9_flash_point_list=[
                            SdsSection9FlashPoint(
                                sds_product_id=0,
                                sds_id=obj_in.uuid,
                                flash_point=flash_point.flash_point,
                                flash_point_unit=flash_point.flash_point_unit,
                                flash_point_min=flash_point.flash_point_min,
                                flash_point_max=flash_point.flash_point_max,
                                flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                                measurement_method=flash_point.measurement_method,
                                deleted_at=None,
                            )
                            for flash_point in p.sds_section9_flash_point_list
                        ],
                        sds_section9_boiling_point_list=[
                            SdsSection9BoilingPoint(
                                sds_product_id=0,
                                sds_id=obj_in.uuid,
                                boiling_point=boiling_point.boiling_point,
                                boiling_point_unit=boiling_point.boiling_point_unit,
                                boiling_point_min=boiling_point.boiling_point_min,
                                boiling_point_max=boiling_point.boiling_point_max,
                                boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
                                measurement_method=boiling_point.measurement_method,
                                deleted_at=None,
                            )
                            for boiling_point in p.sds_section9_boiling_point_list
                        ],
                    )
                    for p in obj_in.sds_products
                ],
                sds_section8_list=[
                    SdsSection8(
                        sds_id=obj_in.uuid, skin_protection=section8.skin_protection,
                    )
                    for section8 in obj_in.sds_section8_list
                ],
                sds_section14=SdsSection14(
                    sds_id=obj_in.uuid,
                    un_number=obj_in.sds_section14.un_number,
                    deleted_at=None,
                ),
                sds_type=SdsType(
                    sds_id=obj_in.uuid,
                    language_id=LanguageId.JA,
                    fee=0,
                    is_embedded=False,
                    deleted_at=None,
                ),
            )
            for obj_in in list_obj_in
        ]

        db.add_all(list_db_obj)
        db.flush()
        return list_db_obj

    def update(self, db: Session, *, db_obj: Sds, obj_in: SdsUpdate,) -> Sds:
        sds: Optional[Sds] = (
            db.query(Sds)
            .filter(Sds.uuid == db_obj.uuid)
            .filter(Sds.deleted_at.is_(None))
            .options(
                subqueryload(Sds.sds_products)
                .options(subqueryload(SdsProduct.sds_section2_label))
                .options(subqueryload(SdsProduct.sds_section2_ghs))
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_reproductive_toxicities)
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures
                    )
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_single_exposures)
                )
                .options(
                    subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
                        subqueryload(SdsSection3.material_list).options(
                            subqueryload(SdsSection3Material.cas_list)
                        )
                    )
                )
                .options(subqueryload(SdsProduct.sds_section9_list))
                .options(subqueryload(SdsProduct.sds_section9_flash_point_list))
                .options(subqueryload(SdsProduct.sds_section9_boiling_point_list))
                .options(subqueryload(SdsProduct.sds_section1_manufacturers))
                .options(subqueryload(SdsProduct.sds_section1_importers))
                .options(
                    subqueryload(SdsProduct.sds_section8_acgih_list).options(
                        subqueryload(SdsSection8ACGIH.material_list).options(
                            subqueryload(SdsSection8ACGIHMaterial.cas_list)
                        )
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(
                        subqueryload(SdsSection8DNELDMEL.material_list).options(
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
                        subqueryload(SdsSection15.material_list).options(
                            subqueryload(SdsSection15Material.cas_list)
                        )
                    )
                )
            )
            .options(subqueryload(Sds.sds_section8_list))
            .options(subqueryload(Sds.sds_section14))
            .first()
        )
        if sds is None:
            raise Exception

        db.query(SdsSection15Cas).filter(
            SdsSection15Cas.sds_id == obj_in.uuid).delete()
        db.query(SdsSection15Material).filter(
            SdsSection15Material.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection15).filter(
            SdsSection15.sds_id == obj_in.uuid).delete()
        db.query(SdsSection9BoilingPoint).filter(
            SdsSection9BoilingPoint.sds_id == obj_in.uuid).delete()
        db.query(SdsSection9FlashPoint).filter(
            SdsSection9FlashPoint.sds_id == obj_in.uuid).delete()
        db.query(SdsSection9).filter(
            SdsSection9.sds_id == obj_in.uuid).delete()
        db.query(SdsSection8).filter(
            SdsSection8.sds_id == obj_in.uuid).delete()
        db.query(SdsSection8ACGIHCas).filter(
            SdsSection8ACGIHCas.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8ACGIHMaterial).filter(
            SdsSection8ACGIHMaterial.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8ACGIH).filter(
            SdsSection8ACGIH.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8DNELDMELCas).filter(
            SdsSection8DNELDMELCas.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8DNELDMELMaterial).filter(
            SdsSection8DNELDMELMaterial.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8DNELDMEL).filter(
            SdsSection8DNELDMEL.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8JSOHCas).filter(
            SdsSection8JSOHCas.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8JSOHMaterial).filter(
            SdsSection8JSOHMaterial.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection8JSOH).filter(
            SdsSection8JSOH.sds_id == obj_in.uuid).delete()
        db.query(SdsSection3Cas).filter(
            SdsSection3Cas.sds_id == obj_in.uuid).delete()
        db.query(SdsSection3Material).filter(
            SdsSection3Material.sds_id == obj_in.uuid).delete()
        db.query(SdsSection3).filter(
            SdsSection3.sds_id == obj_in.uuid).delete()
        db.query(SdsSection2Label).filter(
            SdsSection2Label.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection2Ghs).filter(
            SdsSection2Ghs.sds_id == obj_in.uuid).delete()
        db.query(SdsSection2GhsReproductiveToxicity).filter(
            SdsSection2GhsReproductiveToxicity.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection2GhsToxicitySingleExposure).filter(
            SdsSection2GhsToxicitySingleExposure.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection2GhsToxicityRepeatedExposure).filter(
            SdsSection2GhsToxicityRepeatedExposure.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection1Manufacturer).filter(
            SdsSection1Manufacturer.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsSection1Importer).filter(
            SdsSection1Importer.sds_id == obj_in.uuid
        ).delete()
        db.query(SdsProduct).filter(SdsProduct.sds_id == obj_in.uuid).delete()
        db.flush()

        sds.name = obj_in.name
        # replaced_nameはupdateしない
        sds.company_id = obj_in.company_id
        # created_byはupdateしない
        # created_departmentはupdateしない
        sds.updated_by = obj_in.updated_by
        sds.timestamp = obj_in.timestamp
        sds.published_at = obj_in.published_at
        sds.revised_at = obj_in.revised_at
        sds.status_id = obj_in.status_id
        sds.deleted_at = obj_in.deleted_at
        sds.note = obj_in.note
        sds.admin_note = obj_in.admin_note
        sds.sds_products = [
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
                sds_section2_ghs=SdsSection2Ghs(
                    sds_id=p.sds_section2_ghs.sds_id,
                    sds_product_id=None,
                    explosives=p.sds_section2_ghs.explosives,
                    flammable_gases=p.sds_section2_ghs.flammable_gases,
                    aerosols=p.sds_section2_ghs.aerosols,
                    oxidizing_gases=p.sds_section2_ghs.oxidizing_gases,
                    gases_under_pressure=p.sds_section2_ghs.gases_under_pressure,
                    flammable_liquids=p.sds_section2_ghs.flammable_liquids,
                    flammable_solids=p.sds_section2_ghs.flammable_solids,
                    self_reactive=p.sds_section2_ghs.self_reactive,
                    pyrophoric_liquids=p.sds_section2_ghs.pyrophoric_liquids,
                    pyrophoric_solids=p.sds_section2_ghs.pyrophoric_solids,
                    self_heating=p.sds_section2_ghs.self_heating,
                    substances_and_mixtures=p.sds_section2_ghs.substances_and_mixtures,
                    oxidizing_liquids=p.sds_section2_ghs.oxidizing_liquids,
                    oxidizing_solids=p.sds_section2_ghs.oxidizing_solids,
                    organic_peroxides=p.sds_section2_ghs.organic_peroxides,
                    corrosive_to_metals=p.sds_section2_ghs.corrosive_to_metals,
                    desensitized_explosives=p.sds_section2_ghs.desensitized_explosives,
                    acute_toxicity_oral=p.sds_section2_ghs.acute_toxicity_oral,
                    acute_toxicity_dermal=p.sds_section2_ghs.acute_toxicity_dermal,
                    acute_toxicity_inhalation_gases=p.sds_section2_ghs.acute_toxicity_inhalation_gases,
                    acute_toxicity_inhalation_vapours=p.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                    acute_toxicity_inhalation_dusts=p.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                    acute_toxicity_inhalation_mists=p.sds_section2_ghs.acute_toxicity_inhalation_mists,
                    skin_corrosion_irritation=p.sds_section2_ghs.skin_corrosion_irritation,
                    serious_eye_damage_irritation=p.sds_section2_ghs.serious_eye_damage_irritation,
                    respiratory_sensitization=p.sds_section2_ghs.respiratory_sensitization,
                    skin_sensitization=p.sds_section2_ghs.skin_sensitization,
                    germ_cell_mutagenicity=p.sds_section2_ghs.germ_cell_mutagenicity,
                    carcinogenicity=p.sds_section2_ghs.carcinogenicity,
                    aspiration_hazard=p.sds_section2_ghs.aspiration_hazard,
                    hazardous_to_the_aquatic_environment_acute=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                    hazardous_to_the_aquatic_environment_long_term=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                    hazardous_to_the_ozone_layer=p.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    deleted_at=None,
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    SdsSection2GhsReproductiveToxicity(
                        text=t.text, sds_id=p.sds_id, sds_product_id=None
                    )
                    for t in p.sds_section2_ghs_reproductive_toxicities
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    SdsSection2GhsToxicitySingleExposure(
                        text=t.text, sds_id=p.sds_id, sds_product_id=None
                    )
                    for t in p.sds_section2_ghs_toxicity_single_exposures
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    SdsSection2GhsToxicityRepeatedExposure(
                        text=t.text, sds_id=p.sds_id, sds_product_id=None
                    )
                    for t in p.sds_section2_ghs_toxicity_repeated_exposures
                ],
                sds_section3=SdsSection3(
                    sds_id=obj_in.uuid,
                    composition_id=p.sds_section3.composition_id,
                    sds_product_id=0,
                    material_list=[
                        SdsSection3Material(
                            sds_id=obj_in.uuid,
                            sds_section3_id=ss3.sds_section3_id,
                            material_name=ss3.material_name,
                            concentration=ss3.concentration,
                            encs_number=ss3.encs_number,
                            ishl_number=ss3.ishl_number,
                            concentration_inequality_sign=ss3.concentration_inequality_sign,
                            concentration_unit=ss3.concentration_unit,
                            concentration_min=ss3.concentration_min,
                            concentration_max=ss3.concentration_max,
                            cas_list=[
                                SdsSection3Cas(
                                    sds_id=obj_in.uuid,
                                    sds_section3_material_id=0,
                                    cas_number=c.cas_number,
                                    deleted_at=None,
                                )
                                for c in ss3.cas_list
                            ],
                        )
                        for ss3 in p.sds_section3.material_list
                    ],
                ),
                sds_section1_importers=[
                    SdsSection1Importer(
                        sds_id=obj_in.uuid,
                        sds_product_id=0,
                        name=ssi.name,
                        address=ssi.address,
                        phone=ssi.phone,
                        email=ssi.email,
                        deleted_at=None,
                    )
                    for ssi in p.sds_section1_importers
                ],
                sds_section1_manufacturers=[
                    SdsSection1Manufacturer(
                        sds_id=obj_in.uuid,
                        sds_product_id=0,
                        name=ssm.name,
                        address=ssm.address,
                        phone=ssm.phone,
                        email=ssm.email,
                        deleted_at=None,
                    )
                    for ssm in p.sds_section1_manufacturers
                ],
                sds_section8_jsoh_list=[
                    SdsSection8JSOH(
                        sds_id=obj_in.uuid,
                        sds_product_id=None,
                        category_concentration_id=section8.category_concentration_id,
                        category_dust_id=section8.category_dust_id,
                        category_dust_respirable_id=section8.category_dust_respirable_id,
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
                                sds_section8_jsoh_id=None,
                                material_name=material.material_name,
                                cas_list=[
                                    SdsSection8JSOHCas(
                                        sds_id=obj_in.uuid,
                                        sds_section8_jsoh_material_id=None,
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
                        sds_product_id=None,
                        category_user_id=section8.category_user_id,
                        category_term_id=section8.category_term_id,
                        category_dust_route_id=section8.category_dust_route_id,
                        category_measurement_id=section8.category_measurement_id,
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
                                sds_section8_dnel_dmel_id=None,
                                material_name=material.material_name,
                                cas_list=[
                                    SdsSection8DNELDMELCas(
                                        sds_id=obj_in.uuid,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        sds_product_id=None,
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
                                sds_section8_acgih_id=None,
                                material_name=material.material_name,
                                cas_list=[
                                    SdsSection8ACGIHCas(
                                        sds_id=obj_in.uuid,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point=section9.flash_point,
                        physical_condition=section9.physical_condition,
                        form=section9.form,
                        measurement_method=section9.measurement_method,
                        deleted_at=None,
                    )
                    for section9 in p.sds_section9_list
                ],
                sds_section9_flash_point_list=[
                    SdsSection9FlashPoint(
                        sds_id=obj_in.uuid,
                        sds_product_id=0,
                        flash_point=flash_point.flash_point,
                        flash_point_unit=flash_point.flash_point_unit,
                        flash_point_min=flash_point.flash_point_min,
                        flash_point_max=flash_point.flash_point_max,
                        flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                        measurement_method=flash_point.measurement_method,
                        deleted_at=flash_point.deleted_at,
                    )
                    for flash_point in p.sds_section9_flash_point_list
                ],
                sds_section9_boiling_point_list=[
                    SdsSection9BoilingPoint(
                        sds_product_id=0,
                        sds_id=obj_in.uuid,
                        boiling_point=boiling_point.boiling_point,
                        boiling_point_unit=boiling_point.boiling_point_unit,
                        boiling_point_min=boiling_point.boiling_point_min,
                        boiling_point_max=boiling_point.boiling_point_max,
                        boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
                        measurement_method=boiling_point.measurement_method,
                        deleted_at=boiling_point.deleted_at,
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
                        applicable=section15.applicable,
                        material_list=[
                            SdsSection15Material(
                                sds_id=obj_in.uuid,
                                sds_section15_id=None,
                                material_name=material.material_name,
                                cas_list=[
                                    SdsSection15Cas(
                                        sds_id=obj_in.uuid,
                                        sds_section15_material_id=None,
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
        ]

        sds.sds_section8_list = [
            SdsSection8(sds_id=obj_in.uuid,
                        skin_protection=section8.skin_protection,)
            for section8 in obj_in.sds_section8_list
        ]
        sds.sds_section14.un_number = obj_in.sds_section14.un_number

        db.flush()

        return sds

    def update_sds_status_id(
        self, db: Session, *, sds_id: str, obj_in: SdsUpdate,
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
            .options(noload(Sds.assistant_log_section8_list))
            .first()
        )

        sds.status_id = obj_in.status_id

        db.flush()

        return sds

    def updateDeletedAtBulk(
        self, db: Session, *, uuid_list: list[str], deleted_at: datetime.datetime,
    ) -> List[Sds]:
        sdses: List[Sds] = (
            db.query(Sds)
            .filter(Sds.uuid.in_(uuid_list))
            .filter(Sds.deleted_at.is_(None))
            .options(
                joinedload(Sds.sds_products)
                .options(joinedload(SdsProduct.sds_section2_label))
                .options(joinedload(SdsProduct.sds_section2_ghs))
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_reproductive_toxicities)
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures
                    )
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_single_exposures)
                )
                .options(
                    subqueryload(SdsProduct.sds_section3).options(
                        subqueryload(SdsSection3.material_list).options(
                            subqueryload(SdsSection3Material.cas_list)
                        )
                    )
                )
                .options(joinedload(SdsProduct.sds_section9_list))
                .options(joinedload(SdsProduct.sds_section9_boiling_point_list))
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
                    subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(
                        subqueryload(SdsSection8DNELDMEL.material_list).options(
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
            .all()
        )

        for sds in sdses:
            sds.deleted_at = deleted_at
            sds.sds_section14.deleted_at = deleted_at
            for section8 in sds.sds_section8_list:
                section8.deleted_at = deleted_at
            for sds_product in sds.sds_products:
                sds_product.deleted_at = deleted_at
                sds_product.sds_section2_label.deleted_at = deleted_at
                sds_product.sds_section2_ghs.deleted_at = deleted_at
                for toxicity in sds_product.sds_section2_ghs_reproductive_toxicities:
                    toxicity.deleted_at = deleted_at
                for (
                    exposure
                ) in sds_product.sds_section2_ghs_toxicity_repeated_exposures:
                    exposure.deleted_at = deleted_at
                for exposure in sds_product.sds_section2_ghs_toxicity_single_exposures:
                    exposure.deleted_at = deleted_at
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
                for boiling_point in sds_product.sds_section9_boiling_point_list:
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
                .options(joinedload(SdsProduct.sds_section2_ghs))
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_reproductive_toxicities)
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures
                    )
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_single_exposures)
                )
                .options(
                    subqueryload(SdsProduct.sds_section3).options(
                        subqueryload(SdsSection3.material_list).options(
                            subqueryload(SdsSection3Material.cas_list)
                        )
                    )
                )
                .options(joinedload(SdsProduct.sds_section9_list))
                .options(joinedload(SdsProduct.sds_section9_flash_point_list))
                .options(joinedload(SdsProduct.sds_section9_boiling_point_list))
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
                    subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(
                        subqueryload(SdsSection8DNELDMEL.material_list).options(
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
            .all()
        )

        for sds in sdses:
            sds.deleted_at = deleted_at
            sds.sds_section14.deleted_at = deleted_at
            for section8 in sds.sds_section8_list:
                section8.deleted_at = deleted_at
            for sds_product in sds.sds_products:
                sds_product.deleted_at = deleted_at
                sds_product.sds_section2_label.deleted_at = deleted_at
                sds_product.sds_section2_ghs.deleted_at = deleted_at
                for toxicity in sds_product.sds_section2_ghs_reproductive_toxicities:
                    toxicity.deleted_at = deleted_at
                for (
                    exposure
                ) in sds_product.sds_section2_ghs_toxicity_repeated_exposures:
                    exposure.deleted_at = deleted_at
                for exposure in sds_product.sds_section2_ghs_toxicity_single_exposures:
                    exposure.deleted_at = deleted_at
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
                for boiling_point in sds_product.sds_section9_boiling_point_list:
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
            target_datetime = datetime.datetime.now() - datetime.timedelta(minutes=specify_within_minutes)
            query = db.query(Sds).filter(
                Sds.status_id == StatusId.ASSORT,
                Sds.created_at >= target_datetime,
                Sds.deleted_at.is_(None),
            ).all()

        return query


sds = CRUDSds(Sds)
