import datetime
from typing import Optional

import pytest
from app import crud
from app.constant.enum import StatusId
from app.core.config import settings
from app.models import Sds
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_success_with_assistant_user_nodata(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": create_sds_first_check_processing_nodata.status_id,
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_first_check_processing_nodata.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_assistant_user.uuid,
        "sds_section8_list": [
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "0",
                "deleted_at": None,
            },
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "1",
                "deleted_at": None,
            },
        ],
        "products": [
            {
                "id": 0,
                "name": f"{i}",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section2_label": {
                    "id": 0,
                    "sds_product_id": 0,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": 0,
                    "sds_product_id": 0,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "text": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "text": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "text": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section3": {
                    "id": 0,
                    "sds_product_id": 0,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": 0,
                            "sds_section3_id": 0,
                            "material_name": f"{i}{j}",
                            "concentration": f"{i}{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "encs_number": f"{i}{j}",
                            "ishl_number": f"{i}{j}",
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": 0,
                                    "sds_section3_material_id": 0,
                                    "cas_number": f"{i}{j}{k}",
                                    "deleted_at": None,
                                }
                                for k in range(3)
                            ],
                        }
                        for j in range(3)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "category": f"{i}{j}",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_section8_acgih_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_section8_acgih_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "category_user": f"{i}{j}",
                        "category_term": f"{i}{j}",
                        "category_dust_route": f"{i}{j}",
                        "category_measurement": f"{i}{j}",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_section8_dnel_dmel_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_section8_dnel_dmel_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "category_concentration": f"{i}{j}",
                        "category_dust": f"{i}{j}",
                        "category_dust_respirable": f"{i}{j}",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_section8_jsoh_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_section8_jsoh_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section9_list": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "condition": f"{i}{j}",
                        "flash_point": f"{i}{j}",
                        "physical_condition": f"{i}{j}",
                        "form": f"{i}{j}",
                        "measurement_method": f"{i}{j}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": 0,
                                "sds_section9_id": 0,
                                "flash_point": f"{i}{j}{k}",
                                "flash_point_unit": f"{i}{j}{k}",
                                "flash_point_min": k,
                                "flash_point_max": k,
                                "flash_point_inequarity_sign_min": f"{i}{j}{k}",
                                "flash_point_inequarity_sign_max": f"{i}{j}{k}",
                                "measurement_method": f"{i}{j}{k}",
                            }
                            for k in range(3)
                        ],
                        "boiling_point_list": [
                            {
                                "id": 0,
                                "sds_section9_id": 0,
                                "boiling_point": f"{i}{j}{k}",
                                "boiling_point_unit": f"{i}{j}{k}",
                                "boiling_point_min": k,
                                "boiling_point_max": k,
                                "boiling_point_inequarity_sign_min": f"{i}{j}{k}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}{k}",
                                "measurement_method": f"{i}{j}{k}",
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section15_list": [
                    {
                        "id": 0,
                        "sds_product_id": 0,
                        "law": f"{i}{j}",
                        "regulation1": f"{i}{j}",
                        "regulation2": f"{i}{j}",
                        "regulation3": f"{i}{j}",
                        "regulation4": f"{i}{j}",
                        "regulation5": f"{i}{j}",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_section15_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_section15_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
            }
            for i in range(3)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_first_check_processing_nodata.uuid}",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_first_check_processing_nodata.uuid,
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
        raise ValueError("sds is None")

    assert r.status_code == 200

    assert sds.id == create_sds_first_check_processing_nodata.id
    assert sds.uuid == create_sds_first_check_processing_nodata.uuid
    assert sds.name == create_sds_first_check_processing_nodata.name
    assert sds.replaced_name == create_sds_first_check_processing_nodata.replaced_name
    assert sds.timestamp == create_sds_first_check_processing_nodata.timestamp
    assert sds.company_id == create_sds_first_check_processing_nodata.company_id
    assert sds.updated_by == create_assistant_user.uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_first_check_processing_nodata.status_id

    assert len(sds.sds_section8_list) == 2
    sds.sds_section8_list.sort(key=lambda x: x.id)
    for i, section8 in enumerate(sds.sds_section8_list):
        assert section8.skin_protection == f"{i}"

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        assert len(product.sds_section1_importers) == 3
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"{i}{j}"
            assert importer.address == f"{i}{j}"
            assert importer.phone == f"{i}{j}"
            assert importer.email == f"{i}{j}"

        assert len(product.sds_section1_manufacturers) == 3
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"{i}{j}"
            assert manufacturer.address == f"{i}{j}"
            assert manufacturer.phone == f"{i}{j}"
            assert manufacturer.email == f"{i}{j}"

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.text)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 3
        for j, toxicity in enumerate(product.sds_section2_ghs_reproductive_toxicities):
            assert toxicity.text == f"{i}{j}"

        product.sds_section2_ghs_toxicity_single_exposures.sort(key=lambda x: x.text)
        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 3
        for j, toxicity in enumerate(
            product.sds_section2_ghs_toxicity_single_exposures
        ):
            assert toxicity.text == f"{i}{j}"

        product.sds_section2_ghs_toxicity_repeated_exposures.sort(key=lambda x: x.text)
        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 3
        for j, toxicity in enumerate(
            product.sds_section2_ghs_toxicity_repeated_exposures
        ):
            assert toxicity.text == f"{i}{j}"

        assert len(product.sds_section3.material_list) == 3
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, material in enumerate(product.sds_section3.material_list):
            assert material.material_name == f"{i}{j}"
            assert material.concentration == f"{i}{j}"
            assert material.encs_number == f"{i}{j}"
            assert material.ishl_number == f"{i}{j}"
            assert material.concentration_inequarity_sign_min == "≦"
            assert material.concentration_inequarity_sign_max == "≦"
            assert material.concentration_unit == "%"
            assert material.concentration_min == 9.5
            assert material.concentration_max == 80.5

            assert len(material.cas_list) == 3
            material.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(material.cas_list):
                assert cas.cas_number == f"{i}{j}{k}"

        assert len(product.sds_section8_acgih_list) == 3
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert section8.category == f"{i}{j}"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_dnel_dmel_list) == 3
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert section8.category_user == f"{i}{j}"
            assert section8.category_term == f"{i}{j}"
            assert section8.category_dust_route == f"{i}{j}"
            assert section8.category_measurement == f"{i}{j}"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_jsoh_list) == 3
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.category_concentration == f"{i}{j}"
            assert section8.category_dust == f"{i}{j}"
            assert section8.category_dust_respirable == f"{i}{j}"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section9_list) == 3
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"{i}{j}"
            assert section9.flash_point == f"{i}{j}"
            assert section9.physical_condition == f"{i}{j}"
            assert section9.form == f"{i}{j}"
            assert section9.measurement_method == f"{i}{j}"
            
            assert len(section9.flash_point_list) == 3
            section9.flash_point_list.sort(key=lambda x: x.flash_point)
            for k, flash_point in enumerate(section9.flash_point_list):
                assert flash_point.flash_point == f"{i}{j}{k}"
                assert flash_point.flash_point_unit == f"{i}{j}{k}"
                assert flash_point.flash_point_min == k
                assert flash_point.flash_point_max == k
                assert flash_point.flash_point_inequarity_sign_min == f"{i}{j}{k}"
                assert flash_point.flash_point_inequarity_sign_max == f"{i}{j}{k}"
                assert flash_point.measurement_method == f"{i}{j}{k}"
            
            assert len(section9.boiling_point_list) == 3
            section9.boiling_point_list.sort(key=lambda x: x.boiling_point)
            for k, boiling_point in enumerate(section9.boiling_point_list):
                assert boiling_point.boiling_point == f"{i}{j}{k}"
                assert boiling_point.boiling_point_unit == f"{i}{j}{k}"
                assert boiling_point.boiling_point_min == k
                assert boiling_point.boiling_point_max == k
                assert boiling_point.boiling_point_inequarity_sign_min == f"{i}{j}{k}"
                assert boiling_point.boiling_point_inequarity_sign_max == f"{i}{j}{k}"
                assert boiling_point.measurement_method == f"{i}{j}{k}"

        assert len(product.sds_section15_list) == 3
        product.sds_section15_list.sort(key=lambda x: x.id)
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.law == f"{i}{j}"
            assert section15.regulation1 == f"{i}{j}"
            assert section15.regulation2 == f"{i}{j}"
            assert section15.regulation3 == f"{i}{j}"
            assert section15.regulation4 == f"{i}{j}"
            assert section15.regulation5 == f"{i}{j}"
            assert section15.applicable is True
            section15.material_list.sort(key=lambda x: x.id)
            for k, material in enumerate(section15.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_fail_with_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_completed.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_supervisor_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None}
            for section8 in create_sds_completed.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"1200{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{i}{j}",
                                "flash_point_unit": f"{i}{j}",
                                "flash_point_min": j,
                                "flash_point_max": j,
                                "flash_point_inequarity_sign_min": f"{i}{j}",
                                "flash_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{i}{j}",
                                "boiling_point_unit": f"{i}{j}",
                                "boiling_point_min": j,
                                "boiling_point_max": j,
                                "boiling_point_inequarity_sign_min": f"{i}{j}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_completed.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_completed.uuid}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_fail_with_processed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_processed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_processed.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_supervisor_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None,}
            for section8 in create_sds_processed.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{j}",
                        "phone": f"01223000010{j}",
                        "address": f"東京都千代田区中央1-1-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{j}",
                        "phone": f"01201112220{j}",
                        "address": f"千葉県千葉市西区1-22-0{j}",
                        "email": f"{j}@example.com",
                    }
                    for j, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{j}",
                            "concentration": f"0{j}%",
                            "encs_number": f"190{j}",
                            "ishl_number": f"190{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{k}",
                                    "deleted_at": None,
                                }
                                for k, cas in enumerate(material.cas_list)
                            ],
                        }
                        for j, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"1200{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": 0,
                                "flash_point": f"{i}{j}",
                                "flash_point_unit": f"{i}{j}",
                                "flash_point_min": j,
                                "flash_point_max": j,
                                "flash_point_inequarity_sign_min": f"{i}{j}",
                                "flash_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{i}{j}",
                                "boiling_point_unit": f"{i}{j}",
                                "boiling_point_min": j,
                                "boiling_point_max": j,
                                "boiling_point_inequarity_sign_min": f"{i}{j}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_processed.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_processed.uuid}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_admin_user,
    create_assistant_user,
    create_assistant_log_cross_check_admin,
    create_assistant_log,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "name": create_sds_assort.name,
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_admin_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None,}
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{j}",
                        "phone": f"01223000010{j}",
                        "address": f"東京都千代田区中央1-1-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{j}",
                        "phone": f"01201112220{j}",
                        "address": f"千葉県千葉市西区1-22-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{j}",
                            "concentration": f"0{j}%",
                            "encs_number": f"190{j}",
                            "ishl_number": f"190{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{k}",
                                    "deleted_at": None,
                                }
                                for k, cas in enumerate(material.cas_list)
                            ],
                        }
                        for j, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{j}",
                        "flash_point": f"120{j}℃",
                        "physical_condition": f"粉末0{j}",
                        "form": f"粉末0{j}",
                        "measurement_method": f"COC0{j}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{j}{k}",
                                "flash_point_unit": f"{j}{k}",
                                "flash_point_min": k,
                                "flash_point_max": k,
                                "flash_point_inequarity_sign_min": f"{j}{k}",
                                "flash_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{j}{k}",
                                "boiling_point_unit": f"{j}{k}",
                                "boiling_point_min": k,
                                "boiling_point_max": k,
                                "boiling_point_inequarity_sign_min": f"{j}{k}",
                                "boiling_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for j, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_assort.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    db.commit()
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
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
        raise ValueError("sds is None")

    assert r.status_code == 200

    assert sds.id == create_sds_assort.id
    assert sds.uuid == create_sds_assort.uuid
    assert sds.name == create_sds_assort.name
    assert sds.replaced_name == create_sds_assort.replaced_name
    assert sds.timestamp == create_sds_assort.timestamp
    assert sds.company_id == create_sds_assort.company_id
    assert sds.updated_by == create_admin_user.uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == data["status_id"]

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.id == data["products"][i]["id"]
        assert product.name == f"乾燥剤{i}"

        assert (
            product.sds_section2_ghs.id == data["products"][i]["sds_section2_ghs"]["id"]
        )
        assert product.sds_section2_ghs.explosives == "不安定爆発物 / Unstable Explosive"
        assert product.sds_section2_ghs.flammable_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.aerosols == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.gases_under_pressure == "圧縮ガス / Compressed gas"
        assert product.sds_section2_ghs.flammable_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.flammable_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_reactive == "タイプ A / TypeA"
        assert product.sds_section2_ghs.pyrophoric_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.pyrophoric_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_heating == "区分1 / Category1"
        assert product.sds_section2_ghs.substances_and_mixtures == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.organic_peroxides == "タイプ A / TypeA"
        assert product.sds_section2_ghs.corrosive_to_metals == "区分1 / Category1"
        assert product.sds_section2_ghs.desensitized_explosives == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_oral == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_dermal == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_gases
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_vapours
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_dusts
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_mists
            == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.skin_corrosion_irritation == "区分1A / Category1A"
        assert (
            product.sds_section2_ghs.serious_eye_damage_irritation == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.respiratory_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.skin_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.germ_cell_mutagenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.carcinogenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.aspiration_hazard == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_ozone_layer == "区分1 / Category1"
        )
        assert len(product.sds_section1_importers) == 1
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.id == data["products"][i]["sds_section1_importers"][j]["id"]
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"
            assert importer.email == f"{i}@example.com"

        assert len(product.sds_section1_manufacturers) == 1
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.id == data["products"][i]["sds_section1_manufacturers"][j]["id"]
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"
            assert manufacturer.email == f"{i}@example.com"

        assert (
            product.sds_section2_label.id
            == data["products"][i]["sds_section2_label"]["id"]
        )
        assert (
            product.sds_section2_label.bomb
            == data["products"][i]["sds_section2_label"]["bomb"]
        )
        assert (
            product.sds_section2_label.fire
            == data["products"][i]["sds_section2_label"]["fire"]
        )
        assert (
            product.sds_section2_label.fire_circle
            == data["products"][i]["sds_section2_label"]["fire_circle"]
        )
        assert (
            product.sds_section2_label.gas
            == data["products"][i]["sds_section2_label"]["gas"]
        )
        assert (
            product.sds_section2_label.corrosion
            == data["products"][i]["sds_section2_label"]["corrosion"]
        )
        assert (
            product.sds_section2_label.toxic
            == data["products"][i]["sds_section2_label"]["toxic"]
        )
        assert (
            product.sds_section2_label.exclamation
            == data["products"][i]["sds_section2_label"]["exclamation"]
        )
        assert (
            product.sds_section2_label.health
            == data["products"][i]["sds_section2_label"]["health"]
        )
        assert (
            product.sds_section2_label.environment
            == data["products"][i]["sds_section2_label"]["environment"]
        )
        assert (
            product.sds_section2_label.signal_words
            == data["products"][i]["sds_section2_label"]["signal_words"]
        )

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 1
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )

        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
        )

        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
        )

        assert len(product.sds_section3.material_list) == 1
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3.material_list):
            assert section3.id == data["products"][i]["sds_section3"]["material_list"][j]["id"]
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"
            assert section3.concentration_inequarity_sign_min == "≦"
            assert section3.concentration_inequarity_sign_max == "≦"
            assert section3.concentration_unit == "%"
            assert section3.concentration_min == 9.5
            assert section3.concentration_max == 80.5

            assert len(section3.cas_list) == 1
            section3.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert (
                section8.id == data["products"][i]["sds_section8_acgih_list"][j]["id"]
            )
            assert section8.category == "TLV-TWA"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            assert len(section8.material_list) == 1
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_acgih_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert (
                section8.id
                == data["products"][i]["sds_section8_dnel_dmel_list"][j]["id"]
            )
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "その他"
            assert len(section8.material_list) == 1
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_dnel_dmel_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_jsoh_list) == 1
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.id == data["products"][i]["sds_section8_jsoh_list"][j]["id"]
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            assert len(section8.material_list) == 1
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_jsoh_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.id == data["products"][i]["sds_section9_list"][j]["id"]
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"

            assert len(section9.flash_point_list) == 3
            section9.flash_point_list.sort(key=lambda x: x.flash_point)
            for k, flash_point in enumerate(section9.flash_point_list):
                assert flash_point.flash_point == f"{j}{k}"
                assert flash_point.flash_point_unit == f"{j}{k}"
                assert flash_point.flash_point_min == k
                assert flash_point.flash_point_max == k
                assert flash_point.flash_point_inequarity_sign_min == f"{j}{k}"
                assert flash_point.flash_point_inequarity_sign_max == f"{j}{k}"
                assert flash_point.measurement_method == f"{j}{k}"

            assert len(section9.boiling_point_list) == 3
            section9.boiling_point_list.sort(key=lambda x: x.boiling_point)
            for k, boiling_point in enumerate(section9.boiling_point_list):
                assert boiling_point.boiling_point == f"{j}{k}"
                assert boiling_point.boiling_point_unit == f"{j}{k}"
                assert boiling_point.boiling_point_min == k
                assert boiling_point.boiling_point_max == k
                assert boiling_point.boiling_point_inequarity_sign_min == f"{j}{k}"
                assert boiling_point.boiling_point_inequarity_sign_max == f"{j}{k}"
                assert boiling_point.measurement_method == f"{j}{k}"

        assert len(product.sds_section15_list) == 1
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.id == data["products"][i]["sds_section15_list"][j]["id"]
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for k, material in enumerate(section15.material_list):
                assert material.material_name in ["生石灰00", "生石灰01"]
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "000-000-000"
    assert sds.sds_section14.un_number == "1294|1295"
    assert sds.sds_section14.id == data["sds_section14"]["id"]

    assert len(sds.assistant_log_cross_checks) == 1
    assert (
        sds.assistant_log_cross_checks[0].started_at
        == create_assistant_log_cross_check_admin.started_at
    )
    assert (
        sds.assistant_log_cross_checks[0].user_id
        == create_assistant_log_cross_check_admin.user_id
    )
    assert (
        sds.assistant_log_cross_checks[0].sds_id
        == create_assistant_log_cross_check_admin.sds_id
    )
    assert (
        sds.assistant_log_cross_checks[0].ended_at
        == create_assistant_log_cross_check_admin.ended_at
    )
    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_success_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_supervisor_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None,}
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{j}",
                        "phone": f"01223000010{j}",
                        "address": f"東京都千代田区中央1-1-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{j}",
                        "phone": f"01201112220{j}",
                        "address": f"千葉県千葉市西区1-22-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{j}",
                            "concentration": f"0{j}%",
                            "encs_number": f"190{j}",
                            "ishl_number": f"190{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{k}",
                                    "deleted_at": None,
                                }
                                for k, cas in enumerate(material.cas_list)
                            ],
                        }
                        for j, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{j}",
                        "flash_point": f"120{j}℃",
                        "physical_condition": f"粉末0{j}",
                        "form": f"粉末0{j}",
                        "measurement_method": f"COC0{j}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{j}{k}",
                                "flash_point_unit": f"{j}{k}",
                                "flash_point_min": k,
                                "flash_point_max": k,
                                "flash_point_inequarity_sign_min": f"{j}{k}",
                                "flash_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{j}{k}",
                                "boiling_point_unit": f"{j}{k}",
                                "boiling_point_min": k,
                                "boiling_point_max": k,
                                "boiling_point_inequarity_sign_min": f"{j}{k}",
                                "boiling_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for j, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_assort.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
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
        raise ValueError("sds is None")

    assert r.status_code == 200

    assert sds.id == create_sds_assort.id
    assert sds.uuid == create_sds_assort.uuid
    assert sds.name == create_sds_assort.name
    assert sds.replaced_name == create_sds_assort.replaced_name
    assert sds.timestamp == create_sds_assort.timestamp
    assert sds.company_id == create_sds_assort.company_id
    assert sds.updated_by == create_supervisor_user.uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_assort.status_id

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.id == data["products"][i]["id"]
        assert product.name == f"乾燥剤{i}"

        assert (
            product.sds_section2_ghs.id == data["products"][i]["sds_section2_ghs"]["id"]
        )
        assert product.sds_section2_ghs.explosives == "不安定爆発物 / Unstable Explosive"
        assert product.sds_section2_ghs.flammable_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.aerosols == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.gases_under_pressure == "圧縮ガス / Compressed gas"
        assert product.sds_section2_ghs.flammable_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.flammable_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_reactive == "タイプ A / TypeA"
        assert product.sds_section2_ghs.pyrophoric_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.pyrophoric_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_heating == "区分1 / Category1"
        assert product.sds_section2_ghs.substances_and_mixtures == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.organic_peroxides == "タイプ A / TypeA"
        assert product.sds_section2_ghs.corrosive_to_metals == "区分1 / Category1"
        assert product.sds_section2_ghs.desensitized_explosives == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_oral == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_dermal == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_gases
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_vapours
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_dusts
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_mists
            == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.skin_corrosion_irritation == "区分1A / Category1A"
        assert (
            product.sds_section2_ghs.serious_eye_damage_irritation == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.respiratory_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.skin_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.germ_cell_mutagenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.carcinogenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.aspiration_hazard == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_ozone_layer == "区分1 / Category1"
        )
        assert len(product.sds_section1_importers) == 1
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.id == data["products"][i]["sds_section1_importers"][j]["id"]
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"
            assert importer.email == f"{i}@example.com"

        assert len(product.sds_section1_manufacturers) == 1
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.id == data["products"][i]["sds_section1_manufacturers"][j]["id"]
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"
            assert manufacturer.email == f"{i}@example.com"

        assert (
            product.sds_section2_label.id
            == data["products"][i]["sds_section2_label"]["id"]
        )
        assert (
            product.sds_section2_label.bomb
            == data["products"][i]["sds_section2_label"]["bomb"]
        )
        assert (
            product.sds_section2_label.fire
            == data["products"][i]["sds_section2_label"]["fire"]
        )
        assert (
            product.sds_section2_label.fire_circle
            == data["products"][i]["sds_section2_label"]["fire_circle"]
        )
        assert (
            product.sds_section2_label.gas
            == data["products"][i]["sds_section2_label"]["gas"]
        )
        assert (
            product.sds_section2_label.corrosion
            == data["products"][i]["sds_section2_label"]["corrosion"]
        )
        assert (
            product.sds_section2_label.toxic
            == data["products"][i]["sds_section2_label"]["toxic"]
        )
        assert (
            product.sds_section2_label.exclamation
            == data["products"][i]["sds_section2_label"]["exclamation"]
        )
        assert (
            product.sds_section2_label.health
            == data["products"][i]["sds_section2_label"]["health"]
        )
        assert (
            product.sds_section2_label.environment
            == data["products"][i]["sds_section2_label"]["environment"]
        )
        assert (
            product.sds_section2_label.signal_words
            == data["products"][i]["sds_section2_label"]["signal_words"]
        )

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 1
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )

        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
        )

        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
        )

        assert len(product.sds_section3.material_list) == 1
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3.material_list):
            assert section3.id == data["products"][i]["sds_section3"]["material_list"][j]["id"]
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"
            assert section3.concentration_inequarity_sign_min == "≦"
            assert section3.concentration_inequarity_sign_max == "≦"
            assert section3.concentration_unit == "%"
            assert section3.concentration_min == 9.5
            assert section3.concentration_max == 80.5

            assert len(section3.cas_list) == 1
            section3.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert (
                section8.id == data["products"][i]["sds_section8_acgih_list"][j]["id"]
            )
            assert section8.category == "TLV-TWA"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_acgih_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert (
                section8.id
                == data["products"][i]["sds_section8_dnel_dmel_list"][j]["id"]
            )
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "その他"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_dnel_dmel_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_jsoh_list) == 1
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.id == data["products"][i]["sds_section8_jsoh_list"][j]["id"]
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_jsoh_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.id == data["products"][i]["sds_section9_list"][j]["id"]
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"
            
            assert len(section9.flash_point_list) == 3
            section9.flash_point_list.sort(key=lambda x: x.flash_point)
            for k, flash_point in enumerate(section9.flash_point_list):
                assert flash_point.flash_point == f"{j}{k}"
                assert flash_point.flash_point_unit == f"{j}{k}"
                assert flash_point.flash_point_min == k
                assert flash_point.flash_point_max == k
                assert flash_point.flash_point_inequarity_sign_min == f"{j}{k}"
                assert flash_point.flash_point_inequarity_sign_max == f"{j}{k}"
                assert flash_point.measurement_method == f"{j}{k}"
            
            assert len(section9.boiling_point_list) == 3
            section9.boiling_point_list.sort(key=lambda x: x.boiling_point)
            for k, boiling_point in enumerate(section9.boiling_point_list):
                assert boiling_point.boiling_point == f"{j}{k}"
                assert boiling_point.boiling_point_unit == f"{j}{k}"
                assert boiling_point.boiling_point_min == k
                assert boiling_point.boiling_point_max == k
                assert boiling_point.boiling_point_inequarity_sign_min == f"{j}{k}"
                assert boiling_point.boiling_point_inequarity_sign_max == f"{j}{k}"
                assert boiling_point.measurement_method == f"{j}{k}"

            

        assert len(product.sds_section15_list) == 1
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.id == data["products"][i]["sds_section15_list"][j]["id"]
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for k, material in enumerate(section15.material_list):
                assert material.material_name in ["生石灰00", "生石灰01"]
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "000-000-000"
    assert sds.sds_section14.un_number == "1294|1295"
    assert sds.sds_section14.id == data["sds_section14"]["id"]

    assert len(sds.assistant_log_cross_checks) == 1
    assert (
        sds.assistant_log_cross_checks[0].started_at
        == create_assistant_log_cross_check.started_at
    )
    assert (
        sds.assistant_log_cross_checks[0].user_id
        == create_assistant_log_cross_check.user_id
    )
    assert (
        sds.assistant_log_cross_checks[0].sds_id
        == create_assistant_log_cross_check.sds_id
    )
    assert (
        sds.assistant_log_cross_checks[0].ended_at
        == create_assistant_log_cross_check.ended_at
    )
    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_assistant_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None,}
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{j}",
                        "phone": f"01223000010{j}",
                        "address": f"東京都千代田区中央1-1-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{j}",
                        "phone": f"01201112220{j}",
                        "address": f"千葉県千葉市西区1-22-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{j}",
                            "concentration": f"0{j}%",
                            "encs_number": f"190{j}",
                            "ishl_number": f"190{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{k}",
                                    "deleted_at": None,
                                }
                                for k, cas in enumerate(material.cas_list)
                            ],
                        }
                        for j, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{j}",
                        "flash_point": f"120{j}℃",
                        "physical_condition": f"粉末0{j}",
                        "form": f"粉末0{j}",
                        "measurement_method": f"COC0{j}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{j}{k}",
                                "flash_point_unit": f"{j}{k}",
                                "flash_point_min": k,
                                "flash_point_max": k,
                                "flash_point_inequarity_sign_min": f"{j}{k}",
                                "flash_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{j}{k}",
                                "boiling_point_unit": f"{j}{k}",
                                "boiling_point_min": k,
                                "boiling_point_max": k,
                                "boiling_point_inequarity_sign_min": f"{j}{k}",
                                "boiling_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for j, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_assort.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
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
        raise ValueError("sds is None")

    assert r.status_code == 200

    assert sds.id == create_sds_assort.id
    assert sds.uuid == create_sds_assort.uuid
    assert sds.name == create_sds_assort.name
    assert sds.replaced_name == create_sds_assort.replaced_name
    assert sds.timestamp == create_sds_assort.timestamp
    assert sds.company_id == create_sds_assort.company_id
    assert sds.updated_by == create_assistant_user.uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_assort.status_id

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.id == data["products"][i]["id"]
        assert product.name == f"乾燥剤{i}"

        assert (
            product.sds_section2_ghs.id == data["products"][i]["sds_section2_ghs"]["id"]
        )
        assert product.sds_section2_ghs.explosives == "不安定爆発物 / Unstable Explosive"
        assert product.sds_section2_ghs.flammable_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.aerosols == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.gases_under_pressure == "圧縮ガス / Compressed gas"
        assert product.sds_section2_ghs.flammable_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.flammable_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_reactive == "タイプ A / TypeA"
        assert product.sds_section2_ghs.pyrophoric_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.pyrophoric_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_heating == "区分1 / Category1"
        assert product.sds_section2_ghs.substances_and_mixtures == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.organic_peroxides == "タイプ A / TypeA"
        assert product.sds_section2_ghs.corrosive_to_metals == "区分1 / Category1"
        assert product.sds_section2_ghs.desensitized_explosives == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_oral == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_dermal == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_gases
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_vapours
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_dusts
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_mists
            == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.skin_corrosion_irritation == "区分1A / Category1A"
        assert (
            product.sds_section2_ghs.serious_eye_damage_irritation == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.respiratory_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.skin_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.germ_cell_mutagenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.carcinogenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.aspiration_hazard == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_ozone_layer == "区分1 / Category1"
        )
        assert len(product.sds_section1_importers) == 1
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.id == data["products"][i]["sds_section1_importers"][j]["id"]
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"
            assert importer.email == f"{i}@example.com"

        assert len(product.sds_section1_manufacturers) == 1
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.id == data["products"][i]["sds_section1_manufacturers"][j]["id"]
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"
            assert manufacturer.email == f"{i}@example.com"

        assert (
            product.sds_section2_label.id
            == data["products"][i]["sds_section2_label"]["id"]
        )
        assert (
            product.sds_section2_label.bomb
            == data["products"][i]["sds_section2_label"]["bomb"]
        )
        assert (
            product.sds_section2_label.fire
            == data["products"][i]["sds_section2_label"]["fire"]
        )
        assert (
            product.sds_section2_label.fire_circle
            == data["products"][i]["sds_section2_label"]["fire_circle"]
        )
        assert (
            product.sds_section2_label.gas
            == data["products"][i]["sds_section2_label"]["gas"]
        )
        assert (
            product.sds_section2_label.corrosion
            == data["products"][i]["sds_section2_label"]["corrosion"]
        )
        assert (
            product.sds_section2_label.toxic
            == data["products"][i]["sds_section2_label"]["toxic"]
        )
        assert (
            product.sds_section2_label.exclamation
            == data["products"][i]["sds_section2_label"]["exclamation"]
        )
        assert (
            product.sds_section2_label.health
            == data["products"][i]["sds_section2_label"]["health"]
        )
        assert (
            product.sds_section2_label.environment
            == data["products"][i]["sds_section2_label"]["environment"]
        )
        assert (
            product.sds_section2_label.signal_words
            == data["products"][i]["sds_section2_label"]["signal_words"]
        )

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 1
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )

        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
        )

        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
        )

        assert len(product.sds_section3.material_list) == 1
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3.material_list):
            assert section3.id == data["products"][i]["sds_section3"]["material_list"][j]["id"]
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"
            assert section3.concentration_inequarity_sign_min == "≦"
            assert section3.concentration_inequarity_sign_max == "≦"
            assert section3.concentration_unit == "%"
            assert section3.concentration_min == 9.5
            assert section3.concentration_max == 80.5

            assert len(section3.cas_list) == 1
            section3.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert (
                section8.id == data["products"][i]["sds_section8_acgih_list"][j]["id"]
            )
            assert section8.category == "TLV-TWA"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            assert len(section8.material_list) == 1
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_acgih_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert (
                section8.id
                == data["products"][i]["sds_section8_dnel_dmel_list"][j]["id"]
            )
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "その他"
            assert len(section8.material_list) == 1
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_dnel_dmel_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_jsoh_list) == 1
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.id == data["products"][i]["sds_section8_jsoh_list"][j]["id"]
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == "メモ"
            assert len(section8.material_list) == 1
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_jsoh_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.id == data["products"][i]["sds_section9_list"][j]["id"]
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"

            assert len(section9.flash_point_list) == 3
            section9.flash_point_list.sort(key=lambda x: x.flash_point)
            for k, flash_point in enumerate(section9.flash_point_list):
                assert flash_point.flash_point == f"{j}{k}"
                assert flash_point.flash_point_unit == f"{j}{k}"
                assert flash_point.flash_point_min == k
                assert flash_point.flash_point_max == k
                assert flash_point.flash_point_inequarity_sign_min == f"{j}{k}"
                assert flash_point.flash_point_inequarity_sign_max == f"{j}{k}"
                assert flash_point.measurement_method == f"{j}{k}"

            assert len(section9.boiling_point_list) == 3
            section9.boiling_point_list.sort(key=lambda x: x.boiling_point)
            for k, boiling_point in enumerate(section9.boiling_point_list):
                assert boiling_point.boiling_point == f"{j}{k}"
                assert boiling_point.boiling_point_unit == f"{j}{k}"
                assert boiling_point.boiling_point_min == k
                assert boiling_point.boiling_point_max == k
                assert boiling_point.boiling_point_inequarity_sign_min == f"{j}{k}"
                assert boiling_point.boiling_point_inequarity_sign_max == f"{j}{k}"
                assert boiling_point.measurement_method == f"{j}{k}"

        assert len(product.sds_section15_list) == 1
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.id == data["products"][i]["sds_section15_list"][j]["id"]
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for k, material in enumerate(section15.material_list):
                assert material.material_name in ["生石灰00", "生石灰01"]
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "000-000-000"
    assert sds.sds_section14.un_number == "1294|1295"
    assert sds.sds_section14.id == data["sds_section14"]["id"]

    assert len(sds.assistant_log_cross_checks) == 1
    assert (
        sds.assistant_log_cross_checks[0].started_at
        == create_assistant_log_cross_check.started_at
    )
    assert (
        sds.assistant_log_cross_checks[0].user_id
        == create_assistant_log_cross_check.user_id
    )
    assert (
        sds.assistant_log_cross_checks[0].sds_id
        == create_assistant_log_cross_check.sds_id
    )
    assert (
        sds.assistant_log_cross_checks[0].ended_at
        == create_assistant_log_cross_check.ended_at
    )
    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "un_number": "1294|1295",
        },
        "updated_by": create_user.uuid,
        "sds_section8_list": [
            {"id": section8.id, "skin_protection": "あり", "deleted_at": None,}
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{j}",
                        "phone": f"01223000010{j}",
                        "address": f"東京都千代田区中央1-1-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{j}",
                        "phone": f"01201112220{j}",
                        "address": f"千葉県千葉市西区1-22-0{j}",
                        "email": f"{j}@example.com",
                        "deleted_at": None,
                    }
                    for j, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_product_id": product.id,
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{j}",
                            "concentration": f"0{j}%",
                            "encs_number": f"190{j}",
                            "ishl_number": f"190{j}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{k}",
                                    "deleted_at": None,
                                }
                                for k, cas in enumerate(material.cas_list)
                            ],
                        }
                        for j, material in enumerate(product.sds_section3.material_list)
                    ]
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{j}",
                        "flash_point": f"120{j}℃",
                        "physical_condition": f"粉末0{j}",
                        "form": f"粉末0{j}",
                        "measurement_method": f"COC0{j}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{j}{k}",
                                "flash_point_unit": f"{j}{k}",
                                "flash_point_min": k,
                                "flash_point_max": k,
                                "flash_point_inequarity_sign_min": f"{j}{k}",
                                "flash_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{j}{k}",
                                "boiling_point_unit": f"{j}{k}",
                                "boiling_point_min": k,
                                "boiling_point_max": k,
                                "boiling_point_inequarity_sign_min": f"{j}{k}",
                                "boiling_point_inequarity_sign_max": f"{j}{k}",
                                "measurement_method": f"{j}{k}",
                            }
                            for k, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for j, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{l}{l}{l}-{l}{l}{l}-{l}{l}{l}",
                                        "deleted_at": None,
                                    }
                                    for l, cas in enumerate(material.cas_list)
                                ],
                            }
                            for k, material in enumerate(section15.material_list)
                        ],
                    }
                    for j, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for i, product in enumerate(create_sds_assort.sds_products)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_assistant_log_crosscheck_success_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=supervisor_user_token_headers,
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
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
        raise Exception
    assert sds.status_id == StatusId.SECOND_CHECK_PROCESSING
    assert sds.status_id != create_sds_assort.status_id
    assert sds.uuid == create_sds_assort.uuid
    assert sds.name == create_sds_assort.name
    assert sds.replaced_name == create_sds_assort.replaced_name
    assert sds.timestamp == create_sds_assort.timestamp
    assert sds.company_id == create_sds_assort.company_id
    assert sds.updated_by == create_sds_assort.updated_by
    assert sds.deleted_at == create_sds_assort.deleted_at
    assert sds.published_at == create_sds_assort.published_at
    assert sds.revised_at == create_sds_assort.revised_at
    assert sds.note == create_sds_assort.note

    assert len(sds.sds_products) == len(create_sds_assort.sds_products)
    assert (
        sds.sds_products[0].name == create_sds_assort.sds_products[0].name
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_assort.sds_products[0].sds_id
    )

    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_assort.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_assort.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_assort.sds_products[0].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_assort.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_assort.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_assort.sds_products[0].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_assort.sds_products[0].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_assort.sds_products[0].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_assort.sds_products[0].sds_section2_label.environment
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == create_sds_assort.sds_products[0].sds_section2_label.signal_words
    )

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == create_sds_assort.sds_products[0].sds_section2_ghs.explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.flammable_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == create_sds_assort.sds_products[0].sds_section2_ghs.aerosols
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_gases
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.oxidizing_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.gases_under_pressure
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.flammable_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.flammable_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == create_sds_assort.sds_products[0].sds_section2_ghs.self_reactive
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_solids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == create_sds_assort.sds_products[0].sds_section2_ghs.self_heating
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.substances_and_mixtures
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.oxidizing_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.oxidizing_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.organic_peroxides
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.corrosive_to_metals
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.corrosive_to_metals
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.desensitized_explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_oral
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_dermal
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_vapours
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_dusts
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_mists
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.skin_corrosion_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.serious_eye_damage_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.respiratory_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_sensitization
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.skin_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.germ_cell_mutagenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.carcinogenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.aspiration_hazard
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == create_sds_assort.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_ozone_layer
    )

    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_assistant_log_crosscheck_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 403

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_assistant_log_crosscheck_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert assistant_logs[0].user_id == create_assistant_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING
    assert sds.status_id != create_sds_assort.status_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=assistant_user2_token_headers,
    )
    assert r.status_code == 400

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_assistant_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=15&page=0&status_id_list=20000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 15


def test_admin_get_sdses_success_with_limit(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=50&page=0&status_id_list=20000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 50


def test_admin_get_sdses_success_with_page(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=15&page=3&status_id_list=20000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 5


def test_admin_get_sdses_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_superuser,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=15&page=0&status_id_list=20000",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_sdses_fail_with_success_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=15&page=0&status_id_list=20000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 15


def test_admin_get_sdses_fail_with_success_with_assistant_with_limit(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=50&page=0&status_id_list=20000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    # ASSISTANTは15個だけしか見えない
    assert r.status_code == 200
    assert len(response["sdses"]) == 15


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED),},
        headers=superuser_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert r.status_code == 200
    assert sds.status_id == StatusId.COMPLETED


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_success_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED),},
        headers=manager_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert r.status_code == 200
    assert sds.status_id == StatusId.COMPLETED


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_success_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED),},
        headers=supervisor_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert r.status_code == 200
    assert sds.status_id == StatusId.COMPLETED


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED),},
        headers=assistant_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert r.status_code == 200
    assert sds.status_id == StatusId.COMPLETED


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    normal_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED),},
        headers=normal_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=superuser_token_headers,
    )

    assert r.status_code == 200

    sdses = db.query(Sds).filter(Sds.uuid == create_sds_assort.uuid).all()

    for sds in sdses:
        assert sds.deleted_at == datetime.datetime.now()


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403
