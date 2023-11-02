from datetime import datetime, timedelta, timezone
from typing import Optional

import pytest
from app import crud
from app.models import (Sds, SdsProduct, SdsSection3, SdsSection3Material,
                        SdsSection8ACGIH, SdsSection8ACGIHMaterial,
                        SdsSection8DNELDMEL, SdsSection8DNELDMELMaterial,
                        SdsSection8JSOH, SdsSection8JSOHMaterial, SdsSection9,
                        SdsSection15, SdsSection15Material)
from sqlalchemy.orm import Session, subqueryload


def test_get_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    sds: Optional[Sds] = crud.sds.get_sds(
        db,
        uuid=create_sds_second_check_done.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception("sds is None")

    assert sds.id == create_sds_second_check_done.id
    assert sds.uuid == create_sds_second_check_done.uuid
    assert sds.name == create_sds_second_check_done.name
    assert sds.replaced_name == create_sds_second_check_done.replaced_name
    assert sds.timestamp == create_sds_second_check_done.timestamp
    assert sds.company_id == create_sds_second_check_done.company_id
    assert sds.updated_by == create_sds_second_check_done.updated_by
    assert sds.published_at == create_sds_second_check_done.published_at
    assert sds.revised_at == create_sds_second_check_done.revised_at
    assert sds.note == create_sds_second_check_done.note
    assert sds.admin_note == create_sds_second_check_done.admin_note
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_second_check_done.status_id

    if sds.sds_products[0].sds_section2_label is None:
        raise Exception("sds_section2_label is None")
    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_second_check_done.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_second_check_done.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_second_check_done.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_second_check_done.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.environment
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.signal_words
    )

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.flammable_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.aerosols
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_gases
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.oxidizing_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.gases_under_pressure
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.flammable_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.flammable_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.self_reactive
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_solids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.self_heating
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.substances_and_mixtures
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.oxidizing_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.oxidizing_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.organic_peroxides
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.corrosive_to_metals
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.corrosive_to_metals
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.desensitized_explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_oral
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_dermal
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_vapours
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_dusts
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_mists
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.skin_corrosion_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.serious_eye_damage_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.respiratory_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_sensitization
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.skin_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.germ_cell_mutagenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.carcinogenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.aspiration_hazard
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_ozone_layer
    )

    assert len(sds.sds_section8_list) == 1

    assert len(sds.sds_products) == 1
    for j, product in enumerate(sds.sds_products):
        assert len(product.sds_section1_importers) == 1
        assert len(product.sds_section1_manufacturers) == 1
        assert len(product.sds_section3.material_list) == 1
        for k, material in enumerate(product.sds_section3.material_list):
            assert len(material.cas_list) == 1

        assert len(product.sds_section8_acgih_list) == 1
        assert len(product.sds_section8_jsoh_list) == 1
        assert len(product.sds_section8_dnel_dmel_list) == 1
        assert len(product.sds_section9_list) == 2
        assert len(product.sds_section9_flash_point_list) == 3
        assert len(product.sds_section9_boiling_point_list) == 3

        assert len(product.sds_section2_ghs_reproductive_toxicities) == 1
        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 1

    assert (
        sds.sds_section14.un_number
        == create_sds_second_check_done.sds_section14.un_number
    )


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    crud.sds.delete_company_sdses(
        db=db,
        company_id=create_company.uuid,
        deleted_at=datetime.now(JST),
    )
    db.commit()

    query = db.query(Sds).filter(Sds.company_id == create_company.uuid)
    query = query.options(subqueryload(Sds.sds_products))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_importers,)
    ).options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_manufacturers,)
    )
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
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
            subqueryload(SdsSection3.material_list).options(
                subqueryload(SdsSection3Material.cas_list)
            )
        )
    )
    query = query.options(subqueryload(Sds.sds_section8_list))
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_acgih_list
        ).options(
            subqueryload(SdsSection8ACGIH.material_list).options(
                subqueryload(SdsSection8ACGIHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_jsoh_list
        ).options(
            subqueryload(SdsSection8JSOH.material_list).options(
                subqueryload(SdsSection8JSOHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_dnel_dmel_list
        ).options(
            subqueryload(SdsSection8DNELDMEL.material_list).options(
                subqueryload(SdsSection8DNELDMELMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section9_list)
    ).options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section9_flash_point_list)
    ).options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section9_boiling_point_list)
    )
    query = query.options(subqueryload(Sds.sds_section14))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(
            subqueryload(SdsSection15.material_list).options(
                subqueryload(SdsSection15Material.cas_list)
            )
        )
    )
    sdses = query.all()
    for sds in sdses:
        assert sds.deleted_at is not None
        assert sds.sds_section14.deleted_at is not None
        for section8 in sds.sds_section8_list:
            assert section8.deleted_at is not None
        for product in sds.sds_products:
            assert product.deleted_at is not None
            assert product.sds_section2_ghs.deleted_at is not None
            assert product.sds_section2_label.deleted_at is not None
            for section2 in product.sds_section2_ghs_reproductive_toxicities:
                assert section2.deleted_at is not None
            for section2 in product.sds_section2_ghs_toxicity_repeated_exposures:
                assert section2.deleted_at is not None
            for section2 in product.sds_section2_ghs_toxicity_single_exposures:
                assert section2.deleted_at is not None
            for section1 in product.sds_section1_importers:
                assert section1.deleted_at is not None
            for section1 in product.sds_section1_manufacturers:
                assert section1.deleted_at is not None

            assert product.sds_section3.deleted_at is not None

            for material in product.sds_section3.material_list:
                assert material.deleted_at is not None
                for cas in material.cas_list:
                    assert cas.deleted_at is not None
            for section8_acgih in product.sds_section8_acgih_list:
                assert section8_acgih.deleted_at is not None
                for material in section8_acgih.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_jsoh in product.sds_section8_jsoh_list:
                assert section8_jsoh.deleted_at is not None
                for material in section8_jsoh.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_dnel_dmel in product.sds_section8_dnel_dmel_list:
                assert section8_dnel_dmel.deleted_at is not None
                for material in section8_dnel_dmel.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section9 in product.sds_section9_list:
                assert section9.deleted_at is not None
                for flash_point in section9.flash_point_list:
                    assert flash_point.deleted_at is not None
                for boiling_point in section9.boiling_point_list:
                    assert boiling_point.deleted_at is not None
            for section15 in product.sds_section15_list:
                assert section15.deleted_at is not None
                for material in section15.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
