import datetime
import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, noload, subqueryload

from app import crud, schemas
from app.constant.enum import StatusId
from app.core.config import settings
from app.models import (
    Sds,
    SdsProduct,
    SdsSection3,
    User,
)


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_section8_success_1(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_upload_section8,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/section8_upload_1.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_upload_section8.uuid}/excel/section8",  # noqa
            files={
                "file": (
                    "upload_1.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_before_upload_section8.uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sds_before_upload_section8.uuid
    assert sds.name == create_sds_before_upload_section8.name
    assert sds.timestamp == create_sds_before_upload_section8.timestamp
    assert sds.company_id == create_sds_before_upload_section8.company_id
    assert sds.updated_by == create_sds_before_upload_section8.updated_by
    assert sds.status_id == StatusId.ASSISTANT_DONE
    assert sds.deleted_at == create_sds_before_upload_section8.deleted_at
    assert sds.published_at == datetime.date(2015, 4, 14)
    assert sds.revised_at == datetime.date(2020, 4, 14)
    assert sds.note == create_sds_before_upload_section8.note

    assert sds.deleted_at == create_sds_before_upload_section8.deleted_at

    assert len(sds.sds_section8_list) == 1
    assert sds.sds_section8_list[0].skin_protection == "あり"

    sds.sds_products.sort(key=lambda x: x.id)
    for sds_product in sds.sds_products:
        assert sds_product.sds_section2_label.bomb is True
        assert sds_product.sds_section2_label.fire is True
        assert sds_product.sds_section2_label.fire_circle is True
        assert sds_product.sds_section2_label.gas is True
        assert sds_product.sds_section2_label.toxic is True
        assert sds_product.sds_section2_label.corrosion is True
        assert sds_product.sds_section2_label.exclamation is True
        assert sds_product.sds_section2_label.health is True
        assert sds_product.sds_section2_label.environment is True
        assert sds_product.sds_section2_label.signal_words == "危険 ; Danger"

        assert sds_product.sds_section2_ghs.explosives == "不安定爆発物 ; Unstable Explosive"
        assert sds_product.sds_section2_ghs.flammable_gases == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.aerosols == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.oxidizing_gases == "区分1 ; Category1"
        assert (
            sds_product.sds_section2_ghs.gases_under_pressure == "圧縮ガス ; Compressed gas"
        )
        assert sds_product.sds_section2_ghs.flammable_liquids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.flammable_solids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.self_reactive == "タイプ A ; TypeA"
        assert sds_product.sds_section2_ghs.pyrophoric_liquids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.pyrophoric_solids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.self_heating == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.substances_and_mixtures == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.oxidizing_liquids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.oxidizing_solids == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.organic_peroxides == "タイプ A ; TypeA"
        assert sds_product.sds_section2_ghs.corrosive_to_metals == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.desensitized_explosives == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.acute_toxicity_oral == "区分1 ; Category1"
        assert sds_product.sds_section2_ghs.acute_toxicity_dermal == "区分1 ; Category1"
        assert (
            sds_product.sds_section2_ghs.acute_toxicity_inhalation_gases
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.acute_toxicity_inhalation_vapours
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.acute_toxicity_inhalation_dusts
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.acute_toxicity_inhalation_mists
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.skin_corrosion_irritation
            == "区分1A ; Category1A"
        )
        assert (
            sds_product.sds_section2_ghs.serious_eye_damage_irritation
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.respiratory_sensitization == "区分1 ; Category1"
        )
        assert sds_product.sds_section2_ghs.skin_sensitization == "区分1 ; Category1"
        assert (
            sds_product.sds_section2_ghs.germ_cell_mutagenicity == "区分1A ; Category1A"
        )
        assert sds_product.sds_section2_ghs.carcinogenicity == "区分1A ; Category1A"
        assert sds_product.sds_section2_ghs.aspiration_hazard == "区分1 ; Category1"
        assert (
            sds_product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "区分1 ; Category1"
        )
        assert (
            sds_product.sds_section2_ghs.hazardous_to_the_ozone_layer
            == "区分1 ; Category1"
        )
        assert sds_product.sds_id == create_sds_before_upload_section8.uuid
        assert sds_product.name != ""
        assert len(sds_product.sds_section1_importers) == 1
        for importer in sds_product.sds_section1_importers:
            assert importer.name == "三菱ガス化学株式会社"
            assert importer.address == "東京都千代田区大手町1-2-3"
            assert importer.phone == "03-1234-5678"

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "三菱ガス化学株式会社"
            assert manufacturer.address == "東京都千代田区大手町1-2-3"
            assert manufacturer.phone == "03-1234-5678"

        sds_product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(sds_product.sds_section2_ghs_reproductive_toxicities) == 2
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1B ; Category1B(発生への影響 ; Developmental Effects|骨化遅延 ; Ossification Delay|体重減少 ; Weight Loss)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1A ; Category1A(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|水頭症 ; Hydrocephalus)"
        )

        assert len(sds_product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分2 ; Category2(呼吸器系 ; Respiratory System|全身毒性 ; Systemic Toxicity)"
        )

        assert len(sds_product.sds_section2_ghs_toxicity_repeated_exposures) == 1
        assert (
            sds_product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 ; Category1(気道刺激性 ; Respiratory Tract Irritation)"
        )
    assert len(sds.sds_products) == 2
    assert sds.sds_products[0].name == "エージレス®︎"
    assert sds.sds_products[1].name == "エージレスチェッカー"

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert sds.sds_products[0].sds_section3_list[0].material_name == "オキソメタン"
    assert sds.sds_products[0].sds_section3_list[0].concentration == "1% <"
    assert sds.sds_products[0].sds_section3_list[0].encs_number == "1111-22"
    assert sds.sds_products[0].sds_section3_list[0].ishl_number == "2222-11"
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "50-00-0"
    )

    assert (
        sds.sds_products[0].sds_section3_list[1].material_name
        == "デキサメタゾン（別名：９α－フルオロー１１β，１７α，２１－トリヒドロキシ－１６α－メチルプレグナ－１，４－ジエン－３，２０－ジオン）"
    )
    assert sds.sds_products[0].sds_section3_list[1].concentration == "1% <"
    assert sds.sds_products[0].sds_section3_list[1].encs_number == "1111-22"
    assert sds.sds_products[0].sds_section3_list[1].ishl_number == "2222-11"
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "50-02-2"
    )

    sds.sds_products[1].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section3_list) == 1
    assert (
        sds.sds_products[1].sds_section3_list[0].material_name
        == "その他のもの：アルプラゾラム（ＩＮＮ）、カマゼパム（ＩＮＮ）、クロルジアゼポキシド（ＩＮＮ）、クロナゼパム（ＩＮＮ）、クロラゼペート、デロラゼパム（ＩＮＮ）、ジアゼパム（ＩＮＮ）、エスタゾラム（ＩＮＮ）、ロフラゼプ酸エチル（ＩＮＮ）、フルジアゼパム（ＩＮＮ）、フルニトラゼパム（ＩＮＮ）、フルラゼパム（ＩＮＮ）、ハラゼパム（ＩＮＮ）、ロラゼパム（ＩＮＮ）、ロルメタゼパム（ＩＮＮ）、マジンドール（ＩＮＮ）、メダゼパム（ＩＮＮ）、ミダゾラム（ＩＮＮ）、ニメタゼパム（ＩＮＮ）、ニトラゼパム（ＩＮＮ）、ノルダゼパム"  # noqa
    )
    assert sds.sds_products[1].sds_section3_list[0].concentration == "1% <"
    assert sds.sds_products[1].sds_section3_list[0].encs_number == "1111-22"
    assert sds.sds_products[1].sds_section3_list[0].ishl_number == "2222-11"
    assert len(sds.sds_products[1].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[1].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "58-25-3"
    )

    assert len(sds.sds_products[0].sds_section8_acgih_list) == 1
    assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
    assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_acgih_list[0].other == "other"
    assert len(sds.sds_products[0].sds_section8_acgih_list[0].material_list) == 1
    assert (
        len(sds.sds_products[0].sds_section8_acgih_list[0].material_list[0].cas_list)
        == 1
    )
    assert (
        sds.sds_products[0]
        .sds_section8_acgih_list[0]
        .material_list[0]
        .cas_list[0]
        .cas_number
        == "50-00-0"
    )

    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 1
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
        == "許容濃度 ; Allowable Concentration"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust == "第1種粉塵 ; Class1"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
        == "吸入性粉じん ; Inhalant"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "other"
    assert len(sds.sds_products[0].sds_section8_jsoh_list[0].material_list) == 1
    assert (
        len(sds.sds_products[0].sds_section8_jsoh_list[0].material_list[0].cas_list)
        == 1
    )
    assert (
        sds.sds_products[0]
        .sds_section8_jsoh_list[0]
        .material_list[0]
        .cas_list[0]
        .cas_number
        == "50-00-0"
    )

    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 1
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
        == "作業者 ; Worker"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term == "Long-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
        == "経皮 ; Dermal"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "other"
    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_list) == 1
    assert (
        len(
            sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_list[0].cas_list
        )
        == 1
    )
    assert (
        sds.sds_products[0]
        .sds_section8_dnel_dmel_list[0]
        .material_list[0]
        .cas_list[0]
        .cas_number
        == "50-00-0"
    )

    sds.sds_products[1].sds_section8_acgih_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_acgih_list) == 2
    assert sds.sds_products[1].sds_section8_acgih_list[0].category == "TLV-STEL"
    assert sds.sds_products[1].sds_section8_acgih_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_acgih_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_acgih_list[0].other == "other"

    sds.sds_products[1].sds_section8_acgih_list[0].material_list.sort(
        key=lambda x: x.id
    )
    assert len(sds.sds_products[0].sds_section8_acgih_list[0].material_list) == 1
    assert (
        sds.sds_products[0].sds_section8_acgih_list[0].material_list[0].material_name
        == "オキソメタン"
    )
    assert (
        len(sds.sds_products[0].sds_section8_acgih_list[0].material_list[0].cas_list)
        == 1
    )
    assert (
        sds.sds_products[0]
        .sds_section8_acgih_list[0]
        .material_list[0]
        .cas_list[0]
        .cas_number
        == "50-00-0"
    )

    assert sds.sds_products[1].sds_section8_acgih_list[1].category == "C(Ceiling)"
    assert sds.sds_products[1].sds_section8_acgih_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_acgih_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_acgih_list[1].other == "other"

    assert (
        sds.sds_products[1].sds_section8_acgih_list[1].material_list[0].material_name
        == "その他のもの：アルプラゾラム（ＩＮＮ）、カマゼパム（ＩＮＮ）、クロルジアゼポキシド（ＩＮＮ）、クロナゼパム（ＩＮＮ）、クロラゼペート、デロラゼパム（ＩＮＮ）、ジアゼパム（ＩＮＮ）、エスタゾラム（ＩＮＮ）、ロフラゼプ酸エチル（ＩＮＮ）、フルジアゼパム（ＩＮＮ）、フルニトラゼパム（ＩＮＮ）、フルラゼパム（ＩＮＮ）、ハラゼパム（ＩＮＮ）、ロラゼパム（ＩＮＮ）、ロルメタゼパム（ＩＮＮ）、マジンドール（ＩＮＮ）、メダゼパム（ＩＮＮ）、ミダゾラム（ＩＮＮ）、ニメタゼパム（ＩＮＮ）、ニトラゼパム（ＩＮＮ）、ノルダゼパム"
    )
    assert (
        len(sds.sds_products[1].sds_section8_acgih_list[1].material_list[0].cas_list)
        == 1
    )
    assert (
        sds.sds_products[1]
        .sds_section8_acgih_list[1]
        .material_list[0]
        .cas_list[0]
        .cas_number
        == "58-25-3"
    )

    sds.sds_products[1].sds_section8_jsoh_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_jsoh_list) == 2
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_dust == "第2種粉塵 ; Class2"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_dust_respirable
        == "総粉じん ; Total"
    )
    assert sds.sds_products[1].sds_section8_jsoh_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_jsoh_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_jsoh_list[0].other == "other"
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_dust == "第3種粉塵 ; Class3"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_dust_respirable
        == "その他 ; Other"
    )
    assert sds.sds_products[1].sds_section8_jsoh_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_jsoh_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_jsoh_list[1].other == "other"

    sds.sds_products[1].sds_section8_dnel_dmel_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_dnel_dmel_list) == 2
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_user
        == "消費者 ; Consumer DNEL"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_term == "Short-term"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_dust_route
        == "吸入 ; Inhalation"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_measurement
        == "Local"
    )
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].other == "other"
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_user
        == "その他 ; Other"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_term == "Long-term"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_dust_route
        == "経口 ; Oral"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].other == "other"

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "気体"
        assert section9.flash_point == "1200℃"
        assert section9.physical_condition == "気体"
        assert section9.form == "気体"
        assert section9.measurement_method == "COC"

    assert len(sds.sds_products[1].sds_section9_list) == 1
    for section9 in sds.sds_products[1].sds_section9_list:
        assert section9.condition == "気体"
        assert section9.flash_point == "1200℃"
        assert section9.physical_condition == "気体"
        assert section9.form == "気体"
        assert section9.measurement_method == "COC"

    assert sds.sds_section14.un_number == "1294"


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
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294|1295",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤0",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰00",
                        "concentration": "00%",
                        "encs_number": "1900",
                        "ishl_number": "1900",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-00-00",
                            },
                            {
                                "cas_number": "12-00-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰01",
                        "concentration": "01%",
                        "encs_number": "1901",
                        "ishl_number": "1901",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-01-10",
                            },
                            {
                                "cas_number": "12-01-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "高密度ポリエチレン",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末00",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末00",
                        "form": "粉末00",
                        "measurement_method": "COC00",
                    },
                    {
                        "condition": "粉末01",
                        "flash_point": "1201℃",
                        "physical_condition": "粉末01",
                        "form": "粉末01",
                        "measurement_method": "COC01",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社00",
                        "phone": "012230000100",
                        "address": "東京都千代田区中央1-1-00",
                    },
                    {
                        "name": "山下多商事株式会社01",
                        "phone": "012230000101",
                        "address": "東京都千代田区中央1-1-01",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社00",
                        "phone": "012011122200",
                        "address": "千葉県千葉市西区1-22-00",
                    },
                    {
                        "name": "山下工業株式会社01",
                        "phone": "012011122201",
                        "address": "千葉県千葉市西区1-22-01",
                    },
                ],
            },
            {
                "name": "乾燥剤1",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰10",
                        "concentration": "10%",
                        "encs_number": "1910",
                        "ishl_number": "1910",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-10-00",
                            },
                            {
                                "cas_number": "12-10-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰11",
                        "concentration": "11%",
                        "encs_number": "1911",
                        "ishl_number": "1911",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-11-10",
                            },
                            {
                                "cas_number": "12-11-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "高密度ポリエチレン",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末10",
                        "flash_point": "1210℃",
                        "physical_condition": "粉末10",
                        "form": "粉末10",
                        "measurement_method": "COC10",
                    },
                    {
                        "condition": "粉末11",
                        "flash_point": "1211℃",
                        "physical_condition": "粉末11",
                        "form": "粉末11",
                        "measurement_method": "COC11",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社10",
                        "phone": "012230000110",
                        "address": "東京都千代田区中央1-1-10",
                    },
                    {
                        "name": "山下多商事株式会社11",
                        "phone": "012230000111",
                        "address": "東京都千代田区中央1-1-11",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社10",
                        "phone": "012011122210",
                        "address": "千葉県千葉市西区1-22-10",
                    },
                    {
                        "name": "山下工業株式会社11",
                        "phone": "012011122211",
                        "address": "千葉県千葉市西区1-22-11",
                    },
                ],
            },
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
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294|1295",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤0",
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "警告 ; Warning",
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    },
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                    },
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰00",
                        "concentration": "00%",
                        "encs_number": "1900",
                        "ishl_number": "1900",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-00-00",
                            },
                            {
                                "cas_number": "12-00-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰01",
                        "concentration": "01%",
                        "encs_number": "1901",
                        "ishl_number": "1901",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-01-10",
                            },
                            {
                                "cas_number": "12-01-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰00",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末00",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末00",
                        "form": "粉末00",
                        "measurement_method": "COC00",
                    },
                    {
                        "condition": "粉末01",
                        "flash_point": "1201℃",
                        "physical_condition": "粉末01",
                        "form": "粉末01",
                        "measurement_method": "COC01",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社00",
                        "phone": "012230000100",
                        "address": "東京都千代田区中央1-1-00",
                    },
                    {
                        "name": "山下多商事株式会社01",
                        "phone": "012230000101",
                        "address": "東京都千代田区中央1-1-01",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社00",
                        "phone": "012011122200",
                        "address": "千葉県千葉市西区1-22-00",
                    },
                    {
                        "name": "山下工業株式会社01",
                        "phone": "012011122201",
                        "address": "千葉県千葉市西区1-22-01",
                    },
                ],
            },
            {
                "name": "乾燥剤1",
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "警告 ; Warning",
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                    },
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                    },
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰10",
                        "concentration": "10%",
                        "encs_number": "1910",
                        "ishl_number": "1910",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-10-00",
                            },
                            {
                                "cas_number": "12-10-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰11",
                        "concentration": "11%",
                        "encs_number": "1911",
                        "ishl_number": "1911",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-11-10",
                            },
                            {
                                "cas_number": "12-11-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "高密度ポリエチレン",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末10",
                        "flash_point": "1210℃",
                        "physical_condition": "粉末10",
                        "form": "粉末10",
                        "measurement_method": "COC10",
                    },
                    {
                        "condition": "粉末11",
                        "flash_point": "1211℃",
                        "physical_condition": "粉末11",
                        "form": "粉末11",
                        "measurement_method": "COC11",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社10",
                        "phone": "012230000110",
                        "address": "東京都千代田区中央1-1-10",
                    },
                    {
                        "name": "山下多商事株式会社11",
                        "phone": "012230000111",
                        "address": "東京都千代田区中央1-1-11",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社10",
                        "phone": "012011122210",
                        "address": "千葉県千葉市西区1-22-10",
                    },
                    {
                        "name": "山下工業株式会社11",
                        "phone": "012011122211",
                        "address": "千葉県千葉市西区1-22-11",
                    },
                ],
            },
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
    create_sds_analisys_completed,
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
        "note": "test",
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294|1295",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤0",
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "警告 ; Warning",
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰00",
                        "concentration": "00%",
                        "encs_number": "1900",
                        "ishl_number": "1900",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-00-00",
                            },
                            {
                                "cas_number": "12-00-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰01",
                        "concentration": "01%",
                        "encs_number": "1901",
                        "ishl_number": "1901",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-01-10",
                            },
                            {
                                "cas_number": "12-01-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰00",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末00",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末00",
                        "form": "粉末00",
                        "measurement_method": "COC00",
                    },
                    {
                        "condition": "粉末01",
                        "flash_point": "1201℃",
                        "physical_condition": "粉末01",
                        "form": "粉末01",
                        "measurement_method": "COC01",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社00",
                        "phone": "012230000100",
                        "address": "東京都千代田区中央1-1-00",
                    },
                    {
                        "name": "山下多商事株式会社01",
                        "phone": "012230000101",
                        "address": "東京都千代田区中央1-1-01",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社00",
                        "phone": "012011122200",
                        "address": "千葉県千葉市西区1-22-00",
                    },
                    {
                        "name": "山下工業株式会社01",
                        "phone": "012011122201",
                        "address": "千葉県千葉市西区1-22-01",
                    },
                ],
            },
            {
                "name": "乾燥剤1",
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "警告 ; Warning",
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰10",
                        "concentration": "10%",
                        "encs_number": "1910",
                        "ishl_number": "1910",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-10-00",
                            },
                            {
                                "cas_number": "12-10-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰11",
                        "concentration": "11%",
                        "encs_number": "1911",
                        "ishl_number": "1911",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-11-10",
                            },
                            {
                                "cas_number": "12-11-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末10",
                        "flash_point": "1210℃",
                        "physical_condition": "粉末10",
                        "form": "粉末10",
                        "measurement_method": "COC10",
                    },
                    {
                        "condition": "粉末11",
                        "flash_point": "1211℃",
                        "physical_condition": "粉末11",
                        "form": "粉末11",
                        "measurement_method": "COC11",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社10",
                        "phone": "012230000110",
                        "address": "東京都千代田区中央1-1-10",
                    },
                    {
                        "name": "山下多商事株式会社11",
                        "phone": "012230000111",
                        "address": "東京都千代田区中央1-1-11",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社10",
                        "phone": "012011122210",
                        "address": "千葉県千葉市西区1-22-10",
                    },
                    {
                        "name": "山下工業株式会社11",
                        "phone": "012011122211",
                        "address": "千葉県千葉市西区1-22-11",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Sds = (
        db.query(Sds)
        .filter(Sds.uuid == create_sds_analisys_completed.uuid)
        .options(
            subqueryload(Sds.sds_products)
            .options(subqueryload(SdsProduct.sds_section2_label))
            .options(subqueryload(SdsProduct.sds_section2_ghs))
            .options(subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities))
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_repeated_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section3_list).options(
                    subqueryload(SdsSection3.sds_section3_cas_list)
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(subqueryload(SdsProduct.sds_section8_acgih_list))
            .options(subqueryload(SdsProduct.sds_section8_dnel_dmel_list))
            .options(subqueryload(SdsProduct.sds_section8_jsoh_list))
            .options(subqueryload(SdsProduct.sds_section15_list))
        )
        .options(noload(Sds.sds_section3_list))
        .options(subqueryload(Sds.sds_section8_list))
        .options(noload(Sds.sds_section9_list))
        .options(subqueryload(Sds.sds_section14))
        .first()
    )

    assert r.status_code == 200

    assert sds.id == create_sds_analisys_completed.id
    assert sds.uuid == create_sds_analisys_completed.uuid
    assert sds.name == create_sds_analisys_completed.name
    assert sds.timestamp == create_sds_analisys_completed.timestamp
    assert sds.company_id == create_sds_analisys_completed.company_id
    assert sds.updated_by == create_sds_analisys_completed.updated_by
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

    assert len(sds.sds_products) == 2
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"乾燥剤{i}"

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
        assert len(product.sds_section1_importers) == 2
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"

        assert len(product.sds_section1_manufacturers) == 2
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"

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
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 2
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )
        assert (
            product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"  # noqa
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

        assert len(product.sds_section3_list) == 2
        product.sds_section3_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3_list):
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"

            assert len(section3.sds_section3_cas_list) == 2
            section3.sds_section3_cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.sds_section3_cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for section8 in product.sds_section8_acgih_list:
            assert section8.category == "TLV-TWA"
            assert section8.ppm == "100ppm"
            assert section8.amount == "10mg<"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for section8 in product.sds_section8_dnel_dmel_list:
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.ppm == "10ppm"
            assert section8.amount == "1mg <"
            assert section8.other == "その他"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_jsoh_list) == 1
        for section8 in product.sds_section8_jsoh_list:
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.ppm == "200ppm"
            assert section8.amount == "1ng <"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section15_list) == 1
        for section15 in product.sds_section15_list:
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for material in section8.material_list:
                assert material.material_name == "高密度ポリエチレン"
                for cas in material.cas_list:
                    assert cas.cas_number in [
                        "121-111-111",
                        "212-222-222",
                        "323-333-333",
                    ]

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"

    assert sds.sds_section14.un_number == "1294|1295"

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
    create_sds_analisys_completed,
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
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294|1295",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤0",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰00",
                        "concentration": "00%",
                        "encs_number": "1900",
                        "ishl_number": "1900",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-00-00",
                            },
                            {
                                "cas_number": "12-00-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰01",
                        "concentration": "01%",
                        "encs_number": "1901",
                        "ishl_number": "1901",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-01-10",
                            },
                            {
                                "cas_number": "12-01-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "高密度ポリエチレン",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末00",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末00",
                        "form": "粉末00",
                        "measurement_method": "COC00",
                    },
                    {
                        "condition": "粉末01",
                        "flash_point": "1201℃",
                        "physical_condition": "粉末01",
                        "form": "粉末01",
                        "measurement_method": "COC01",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社00",
                        "phone": "012230000100",
                        "address": "東京都千代田区中央1-1-00",
                    },
                    {
                        "name": "山下多商事株式会社01",
                        "phone": "012230000101",
                        "address": "東京都千代田区中央1-1-01",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社00",
                        "phone": "012011122200",
                        "address": "千葉県千葉市西区1-22-00",
                    },
                    {
                        "name": "山下工業株式会社01",
                        "phone": "012011122201",
                        "address": "千葉県千葉市西区1-22-01",
                    },
                ],
            },
            {
                "name": "乾燥剤1",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰10",
                        "concentration": "10%",
                        "encs_number": "1910",
                        "ishl_number": "1910",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-10-00",
                            },
                            {
                                "cas_number": "12-10-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰11",
                        "concentration": "11%",
                        "encs_number": "1911",
                        "ishl_number": "1911",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-11-10",
                            },
                            {
                                "cas_number": "12-11-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末10",
                        "flash_point": "1210℃",
                        "physical_condition": "粉末10",
                        "form": "粉末10",
                        "measurement_method": "COC10",
                    },
                    {
                        "condition": "粉末11",
                        "flash_point": "1211℃",
                        "physical_condition": "粉末11",
                        "form": "粉末11",
                        "measurement_method": "COC11",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社10",
                        "phone": "012230000110",
                        "address": "東京都千代田区中央1-1-10",
                    },
                    {
                        "name": "山下多商事株式会社11",
                        "phone": "012230000111",
                        "address": "東京都千代田区中央1-1-11",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社10",
                        "phone": "012011122210",
                        "address": "千葉県千葉市西区1-22-10",
                    },
                    {
                        "name": "山下工業株式会社11",
                        "phone": "012011122211",
                        "address": "千葉県千葉市西区1-22-11",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Sds = (
        db.query(Sds)
        .filter(Sds.uuid == create_sds_analisys_completed.uuid)
        .options(
            subqueryload(Sds.sds_products)
            .options(subqueryload(SdsProduct.sds_section2_label))
            .options(subqueryload(SdsProduct.sds_section2_ghs))
            .options(subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities))
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_repeated_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section3_list).options(
                    subqueryload(SdsSection3.sds_section3_cas_list)
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(subqueryload(SdsProduct.sds_section8_acgih_list))
            .options(subqueryload(SdsProduct.sds_section8_dnel_dmel_list))
            .options(subqueryload(SdsProduct.sds_section8_jsoh_list))
            .options(subqueryload(SdsProduct.sds_section15_list))
        )
        .options(subqueryload(Sds.sds_section8_list))
        .options(noload(Sds.sds_section3_list))
        .options(noload(Sds.sds_section9_list))
        .options(subqueryload(Sds.sds_section14))
        .first()
    )

    assert r.status_code == 200

    assert sds.id == create_sds_analisys_completed.id
    assert sds.uuid == create_sds_analisys_completed.uuid
    assert sds.name == create_sds_analisys_completed.name
    assert sds.timestamp == create_sds_analisys_completed.timestamp
    assert sds.company_id == create_sds_analisys_completed.company_id
    assert sds.updated_by == create_sds_analisys_completed.updated_by
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    # Admin以下はstatus_idを変えられないようにする
    assert sds.status_id == create_sds_analisys_completed.status_id

    assert len(sds.sds_products) == 2
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"乾燥剤{i}"

        assert len(product.sds_section1_importers) == 2
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"

        assert len(product.sds_section1_manufacturers) == 2
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"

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

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 2
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )
        assert (
            product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"  # noqa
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

        assert len(sds.sds_section8_list) == 1
        for section8 in sds.sds_section8_list:
            assert section8.skin_protection == "あり"

        assert len(product.sds_section3_list) == 2
        product.sds_section3_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3_list):
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"

            assert len(section3.sds_section3_cas_list) == 2
            section3.sds_section3_cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.sds_section3_cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for section8 in product.sds_section8_acgih_list:
            assert section8.category == "TLV-TWA"
            assert section8.ppm == "100ppm"
            assert section8.amount == "10mg<"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for section8 in product.sds_section8_dnel_dmel_list:
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.ppm == "10ppm"
            assert section8.amount == "1mg <"
            assert section8.other == "その他"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_jsoh_list) == 1
        for section8 in product.sds_section8_jsoh_list:
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.ppm == "200ppm"
            assert section8.amount == "1ng <"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"

    assert sds.sds_section14.un_number == "1294|1295"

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
    create_sds_analisys_completed,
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
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294|1295",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤0",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰00",
                        "concentration": "00%",
                        "encs_number": "1900",
                        "ishl_number": "1900",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-00-00",
                            },
                            {
                                "cas_number": "12-00-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰01",
                        "concentration": "01%",
                        "encs_number": "1901",
                        "ishl_number": "1901",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-01-10",
                            },
                            {
                                "cas_number": "12-01-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末00",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末00",
                        "form": "粉末00",
                        "measurement_method": "COC00",
                    },
                    {
                        "condition": "粉末01",
                        "flash_point": "1201℃",
                        "physical_condition": "粉末01",
                        "form": "粉末01",
                        "measurement_method": "COC01",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社00",
                        "phone": "012230000100",
                        "address": "東京都千代田区中央1-1-00",
                    },
                    {
                        "name": "山下多商事株式会社01",
                        "phone": "012230000101",
                        "address": "東京都千代田区中央1-1-01",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社00",
                        "phone": "012011122200",
                        "address": "千葉県千葉市西区1-22-00",
                    },
                    {
                        "name": "山下工業株式会社01",
                        "phone": "012011122201",
                        "address": "千葉県千葉市西区1-22-01",
                    },
                ],
            },
            {
                "name": "乾燥剤1",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰10",
                        "concentration": "10%",
                        "encs_number": "1910",
                        "ishl_number": "1910",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-10-00",
                            },
                            {
                                "cas_number": "12-10-01",
                            },
                        ],
                    },
                    {
                        "material_name": "生石灰11",
                        "concentration": "11%",
                        "encs_number": "1911",
                        "ishl_number": "1911",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-11-10",
                            },
                            {
                                "cas_number": "12-11-11",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末10",
                        "flash_point": "1210℃",
                        "physical_condition": "粉末10",
                        "form": "粉末10",
                        "measurement_method": "COC10",
                    },
                    {
                        "condition": "粉末11",
                        "flash_point": "1211℃",
                        "physical_condition": "粉末11",
                        "form": "粉末11",
                        "measurement_method": "COC11",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社10",
                        "phone": "012230000110",
                        "address": "東京都千代田区中央1-1-10",
                    },
                    {
                        "name": "山下多商事株式会社11",
                        "phone": "012230000111",
                        "address": "東京都千代田区中央1-1-11",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社10",
                        "phone": "012011122210",
                        "address": "千葉県千葉市西区1-22-10",
                    },
                    {
                        "name": "山下工業株式会社11",
                        "phone": "012011122211",
                        "address": "千葉県千葉市西区1-22-11",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds: Sds = (
        db.query(Sds)
        .filter(Sds.uuid == create_sds_analisys_completed.uuid)
        .options(
            subqueryload(Sds.sds_products)
            .options(subqueryload(SdsProduct.sds_section2_label))
            .options(subqueryload(SdsProduct.sds_section2_ghs))
            .options(subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities))
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_repeated_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section3_list).options(
                    subqueryload(SdsSection3.sds_section3_cas_list)
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(subqueryload(SdsProduct.sds_section8_acgih_list))
            .options(subqueryload(SdsProduct.sds_section8_dnel_dmel_list))
            .options(subqueryload(SdsProduct.sds_section8_jsoh_list))
            .options(subqueryload(SdsProduct.sds_section15_list))
        )
        .options(subqueryload(Sds.sds_section8_list))
        .options(noload(Sds.sds_section3_list))
        .options(noload(Sds.sds_section9_list))
        .options(subqueryload(Sds.sds_section14))
        .first()
    )

    assert r.status_code == 200

    assert sds.id == create_sds_analisys_completed.id
    assert sds.uuid == create_sds_analisys_completed.uuid
    assert sds.name == create_sds_analisys_completed.name
    assert sds.timestamp == create_sds_analisys_completed.timestamp
    assert sds.company_id == create_sds_analisys_completed.company_id
    assert sds.updated_by == create_sds_analisys_completed.updated_by
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    # Admin以下はstatus_idを変えられないようにする
    assert sds.status_id == create_sds_analisys_completed.status_id

    assert len(sds.sds_products) == 2
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"乾燥剤{i}"

        assert len(product.sds_section1_importers) == 2
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"

        assert len(product.sds_section1_manufacturers) == 2
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"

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

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 2
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )
        assert (
            product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"  # noqa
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

        assert len(sds.sds_section8_list) == 1
        for section8 in sds.sds_section8_list:
            assert section8.skin_protection == "あり"

        assert len(product.sds_section3_list) == 2
        product.sds_section3_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3_list):
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"

            assert len(section3.sds_section3_cas_list) == 2
            section3.sds_section3_cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.sds_section3_cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for section8 in product.sds_section8_acgih_list:
            assert section8.category == "TLV-TWA"
            assert section8.ppm == "100ppm"
            assert section8.amount == "10mg<"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for section8 in product.sds_section8_dnel_dmel_list:
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.ppm == "10ppm"
            assert section8.amount == "1mg <"
            assert section8.other == "その他"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section8_jsoh_list) == 1
        for section8 in product.sds_section8_jsoh_list:
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.ppm == "200ppm"
            assert section8.amount == "1ng <"
            assert section8.other == "メモ"
            for material in section8.material_list:
                assert material.material_name == "生石灰00"
                for cas in material.cas_list:
                    assert cas.cas_number == "100-000-000"

        assert len(product.sds_section15_list) == 1
        for section15 in product.sds_section15_list:
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for material in section8.material_list:
                assert material.material_name == "高密度ポリエチレン"
                for cas in material.cas_list:
                    assert cas.cas_number in [
                        "121-111-111",
                        "212-222-222",
                        "323-333-333",
                    ]

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"

    assert sds.sds_section14.un_number == "1294|1295"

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
    create_sds_analisys_completed,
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
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤",
                "sds_section2_label": {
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
                },
                "sds_section2_ghs": {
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
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    }
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"}
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰",
                        "concentration": "100%",
                        "encs_number": "1999",
                        "ishl_number": "1999",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-34-55",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "12-00-00",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "高密度ポリエチレン",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末",
                        "form": "粉末",
                        "measurement_method": "COC",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社",
                        "phone": "0122300001",
                        "address": "東京都千代田区中央1-1-1",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社",
                        "phone": "0120111222",
                        "address": "千葉県千葉市西区1-22-2",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}",  # noqa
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
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=supervisor_user_token_headers,
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get(db=db, uuid=create_sds_analisys_completed.uuid)
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.CROSSCHECKING
    assert sds.status_id != create_sds_analisys_completed.status_id
    assert sds.uuid == create_sds_analisys_completed.uuid
    assert sds.name == create_sds_analisys_completed.name
    assert sds.timestamp == create_sds_analisys_completed.timestamp
    assert sds.company_id == create_sds_analisys_completed.company_id
    assert sds.updated_by == create_sds_analisys_completed.updated_by
    assert sds.deleted_at == create_sds_analisys_completed.deleted_at
    assert sds.published_at == create_sds_analisys_completed.published_at
    assert sds.revised_at == create_sds_analisys_completed.revised_at
    assert sds.note == create_sds_analisys_completed.note

    assert len(sds.sds_products) == len(create_sds_analisys_completed.sds_products)
    assert (
        sds.sds_products[0].name == create_sds_analisys_completed.sds_products[0].name
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_analisys_completed.sds_products[0].sds_id
    )

    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.environment
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.signal_words
    )

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.aerosols
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.gases_under_pressure
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.self_reactive
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.self_heating
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.substances_and_mixtures
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.organic_peroxides
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.corrosive_to_metals
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.corrosive_to_metals
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.desensitized_explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_oral
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_dermal
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_vapours
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_dusts
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_mists
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.skin_corrosion_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.serious_eye_damage_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.respiratory_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_sensitization
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.skin_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.germ_cell_mutagenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.carcinogenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.aspiration_hazard
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == create_sds_analisys_completed.sds_products[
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
    create_sds_analisys_completed,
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 403

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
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
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert assistant_logs[0].user_id == create_assistant_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get(db=db, uuid=create_sds_analisys_completed.uuid)
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.ASSISTANT_CHECKING
    assert sds.status_id != create_sds_analisys_completed.status_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=assistant_user2_token_headers,
    )
    assert r.status_code == 400

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_assistant_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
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
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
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
    create_sdses_analisys_completed,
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
    create_sdses_analisys_completed,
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
    create_sdses_analisys_completed,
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
    create_sdses_analisys_completed,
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
    create_sdses_analisys_completed,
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
def test_update_by_excel_fail_with_cross_check_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_cross_check_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id=create_sds_cross_check_done.uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_1.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_cross_check_done.uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_1.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    assert r.status_code == 400
    response = r.json()
    assert response["message"] == "このSDSはデータが確定しているため、EXCELアップロードができません"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_fail_with_cross_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_cross_checking,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id=create_sds_cross_checking.uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_1.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_cross_checking.uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_1.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    assert r.status_code == 400
    response = r.json()
    assert response["message"] == "このSDSはデータが確定しているため、EXCELアップロードができません"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_1(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_1.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_1.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2022, 5, 1)
    assert sds.revised_at == datetime.date(2022, 7, 1)
    assert sds.note == create_sdses_analisys_completed[0].note

    assert len(sds.sds_products) == 2
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name != ""
        assert len(sds_product.sds_section1_importers) == 1
        for importer in sds_product.sds_section1_importers:
            assert importer.name == "三菱ガス化学株式会社"
            assert importer.address == "東京都千代田区大手町1-2-3"
            assert importer.phone == "03-1234-5678"

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "三菱ガス化学株式会社"
            assert manufacturer.address == "東京都千代田区大手町1-2-3"
            assert manufacturer.phone == "03-1234-5678"

    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_section8_list) == 1
    assert sds.sds_section8_list[0].skin_protection == "あり"

    sds.sds_products.sort(key=lambda x: x.id)
    assert len(sds.sds_products) == 2
    assert sds.sds_products[0].name == "エージレス®︎"
    assert sds.sds_products[1].name == "エージレスチェッカー"

    assert sds.sds_products[0].sds_section2_label.bomb == True
    assert sds.sds_products[0].sds_section2_label.fire == True
    assert sds.sds_products[0].sds_section2_label.fire_circle == True
    assert sds.sds_products[0].sds_section2_label.gas == True
    assert sds.sds_products[0].sds_section2_label.toxic == True
    assert sds.sds_products[0].sds_section2_label.corrosion == True
    assert sds.sds_products[0].sds_section2_label.exclamation == True
    assert sds.sds_products[0].sds_section2_label.health == True
    assert sds.sds_products[0].sds_section2_label.environment == True
    assert sds.sds_products[0].sds_section2_label.signal_words == "危険 ; Danger"

    assert sds.sds_products[0].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[0].sds_section2_ghs.sds_product_id is not None
    assert (
        sds.sds_products[0].sds_section2_ghs.explosives == "不安定爆発物 ; Unstable Explosive"
    )
    assert sds.sds_products[0].sds_section2_ghs.flammable_gases == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.aerosols == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == "圧縮ガス ; Compressed gas"
    )
    assert sds.sds_products[0].sds_section2_ghs.flammable_liquids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.flammable_solids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.self_reactive == "タイプ A ; TypeA"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.self_heating == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == "区分1 ; Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_liquids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_solids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.organic_peroxides == "タイプ A ; TypeA"
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == "区分1 ; Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == "区分1A ; Category1A"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == "区分1 ; Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == "区分1A ; Category1A"
    )
    assert sds.sds_products[0].sds_section2_ghs.carcinogenicity == "区分1A ; Category1A"
    assert sds.sds_products[0].sds_section2_ghs.aspiration_hazard == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == "区分1 ; Category1"
    )

    sds.sds_products[0].sds_section2_ghs_reproductive_toxicities.sort(
        key=lambda x: x.id
    )
    assert len(sds.sds_products[0].sds_section2_ghs_reproductive_toxicities) == 2
    assert (
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[1].text
        == "区分1B ; Category1B(発生への影響 ; Developmental Effects|骨化遅延 ; Ossification Delay|体重減少 ; Weight Loss)"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[0].text
        == "区分1A ; Category1A(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|水頭症 ; Hydrocephalus)"
    )

    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures[0].text
        == "区分2 ; Category2(呼吸器系 ; Respiratory System|全身毒性 ; Systemic Toxicity)"
    )

    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures[0].text
        == "区分1 ; Category1(気道刺激性 ; Respiratory Tract Irritation)"
    )

    assert sds.sds_products[1].sds_section2_label.bomb == True
    assert sds.sds_products[1].sds_section2_label.fire == True
    assert sds.sds_products[1].sds_section2_label.fire_circle == True
    assert sds.sds_products[1].sds_section2_label.gas == True
    assert sds.sds_products[1].sds_section2_label.toxic == True
    assert sds.sds_products[1].sds_section2_label.corrosion == True
    assert sds.sds_products[1].sds_section2_label.exclamation == True
    assert sds.sds_products[1].sds_section2_label.health == True
    assert sds.sds_products[1].sds_section2_label.environment == True
    assert sds.sds_products[1].sds_section2_label.signal_words == "危険 ; Danger"

    assert sds.sds_products[1].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[1].sds_section2_ghs.sds_product_id is not None
    assert (
        sds.sds_products[1].sds_section2_ghs.explosives == "不安定爆発物 ; Unstable Explosive"
    )
    assert sds.sds_products[1].sds_section2_ghs.flammable_gases == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.aerosols == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.oxidizing_gases == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.gases_under_pressure
        == "圧縮ガス ; Compressed gas"
    )
    assert sds.sds_products[1].sds_section2_ghs.flammable_liquids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.flammable_solids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.self_reactive == "タイプ A ; TypeA"
    assert sds.sds_products[1].sds_section2_ghs.pyrophoric_liquids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.pyrophoric_solids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.self_heating == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.substances_and_mixtures
        == "区分1 ; Category1"
    )
    assert sds.sds_products[1].sds_section2_ghs.oxidizing_liquids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.oxidizing_solids == "区分1 ; Category1"
    assert sds.sds_products[1].sds_section2_ghs.organic_peroxides == "タイプ A ; TypeA"
    assert sds.sds_products[1].sds_section2_ghs.corrosive_to_metals == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.desensitized_explosives
        == "区分1 ; Category1"
    )
    assert sds.sds_products[1].sds_section2_ghs.acute_toxicity_oral == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.acute_toxicity_dermal == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.skin_corrosion_irritation
        == "区分1A ; Category1A"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.serious_eye_damage_irritation
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.respiratory_sensitization
        == "区分1 ; Category1"
    )
    assert sds.sds_products[1].sds_section2_ghs.skin_sensitization == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.germ_cell_mutagenicity
        == "区分1A ; Category1A"
    )
    assert sds.sds_products[1].sds_section2_ghs.carcinogenicity == "区分1A ; Category1A"
    assert sds.sds_products[1].sds_section2_ghs.aspiration_hazard == "区分1 ; Category1"
    assert (
        sds.sds_products[1].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[
            1
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 ; Category1"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs.hazardous_to_the_ozone_layer
        == "区分1 ; Category1"
    )

    sds.sds_products[1].sds_section2_ghs_reproductive_toxicities.sort(
        key=lambda x: x.id
    )
    assert len(sds.sds_products[1].sds_section2_ghs_reproductive_toxicities) == 2
    assert (
        sds.sds_products[1].sds_section2_ghs_reproductive_toxicities[1].text
        == "区分1B ; Category1B(発生への影響 ; Developmental Effects|骨化遅延 ; Ossification Delay|体重減少 ; Weight Loss)"
    )
    assert (
        sds.sds_products[1].sds_section2_ghs_reproductive_toxicities[0].text
        == "区分1A ; Category1A(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|水頭症 ; Hydrocephalus)"
    )

    assert len(sds.sds_products[1].sds_section2_ghs_toxicity_single_exposures) == 1
    assert (
        sds.sds_products[1].sds_section2_ghs_toxicity_single_exposures[0].text
        == "区分2 ; Category2(呼吸器系 ; Respiratory System|全身毒性 ; Systemic Toxicity)"
    )

    assert len(sds.sds_products[1].sds_section2_ghs_toxicity_repeated_exposures) == 1
    assert (
        sds.sds_products[1].sds_section2_ghs_toxicity_repeated_exposures[0].text
        == "区分1 ; Category1(気道刺激性 ; Respiratory Tract Irritation)"
    )

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert sds.sds_products[0].sds_section3_list[0].material_name == "オキソメタン"
    assert sds.sds_products[0].sds_section3_list[0].concentration == "1% <"
    assert sds.sds_products[0].sds_section3_list[0].encs_number == "1111-22"
    assert sds.sds_products[0].sds_section3_list[0].ishl_number == "2222-11"
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "50-00-0"
    )

    assert (
        sds.sds_products[0].sds_section3_list[1].material_name
        == "デキサメタゾン（別名：９α－フルオロー１１β，１７α，２１－トリヒドロキシ－１６α－メチルプレグナ－１，４－ジエン－３，２０－ジオン）"
    )
    assert sds.sds_products[0].sds_section3_list[1].concentration == "1% <"
    assert sds.sds_products[0].sds_section3_list[1].encs_number == "1111-22"
    assert sds.sds_products[0].sds_section3_list[1].ishl_number == "2222-11"
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "50-02-2"
    )

    sds.sds_products[1].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section3_list) == 1
    assert (
        sds.sds_products[1].sds_section3_list[0].material_name
        == "その他のもの：アルプラゾラム（ＩＮＮ）、カマゼパム（ＩＮＮ）、クロルジアゼポキシド（ＩＮＮ）、クロナゼパム（ＩＮＮ）、クロラゼペート、デロラゼパム（ＩＮＮ）、ジアゼパム（ＩＮＮ）、エスタゾラム（ＩＮＮ）、ロフラゼプ酸エチル（ＩＮＮ）、フルジアゼパム（ＩＮＮ）、フルニトラゼパム（ＩＮＮ）、フルラゼパム（ＩＮＮ）、ハラゼパム（ＩＮＮ）、ロラゼパム（ＩＮＮ）、ロルメタゼパム（ＩＮＮ）、マジンドール（ＩＮＮ）、メダゼパム（ＩＮＮ）、ミダゾラム（ＩＮＮ）、ニメタゼパム（ＩＮＮ）、ニトラゼパム（ＩＮＮ）、ノルダゼパム"  # noqa
    )
    assert sds.sds_products[1].sds_section3_list[0].concentration == "1% <"
    assert sds.sds_products[1].sds_section3_list[0].encs_number == "1111-22"
    assert sds.sds_products[1].sds_section3_list[0].ishl_number == "2222-11"
    assert len(sds.sds_products[1].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[1].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "58-25-3"
    )

    assert len(sds.sds_products[0].sds_section8_acgih_list) == 1
    assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
    assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_acgih_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].material_name == "オキソメタン"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].cas_number == "50-00-0"

    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 1
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
        == "許容濃度 ; Allowable Concentration"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust == "第1種粉塵 ; Class1"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
        == "吸入性粉じん ; Inhalant"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].material_name == "オキソメタン"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].cas_number == "50-00-0"

    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 1
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
        == "作業者 ; Worker"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term == "Long-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
        == "経皮 ; Dermal"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_name == "オキソメタン"
    # assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].cas_number == "50-00-0"

    sds.sds_products[1].sds_section8_acgih_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_acgih_list) == 2
    assert sds.sds_products[1].sds_section8_acgih_list[0].category == "TLV-STEL"
    assert sds.sds_products[1].sds_section8_acgih_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_acgih_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_acgih_list[0].other == "other"
    # assert (
    #     sds.sds_products[1].sds_section8_acgih_list[0].material_name
    #     == "デキサメタゾン（別名：９α－フルオロー１１β，１７α，２１－トリヒドロキシ－１６α－メチルプレグナ－１，４－ジエン－３，２０－ジオン）"
    # )
    # assert sds.sds_products[1].sds_section8_acgih_list[0].cas_number == "50-02-2"

    assert sds.sds_products[1].sds_section8_acgih_list[1].category == "C(Ceiling)"
    assert sds.sds_products[1].sds_section8_acgih_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_acgih_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_acgih_list[1].other == "other"
    # assert (
    #     sds.sds_products[1].sds_section8_acgih_list[1].material_name
    #     == "その他のもの：アルプラゾラム（ＩＮＮ）、カマゼパム（ＩＮＮ）、クロルジアゼポキシド（ＩＮＮ）、クロナゼパム（ＩＮＮ）、クロラゼペート、デロラゼパム（ＩＮＮ）、ジアゼパム（ＩＮＮ）、エスタゾラム（ＩＮＮ）、ロフラゼプ酸エチル（ＩＮＮ）、フルジアゼパム（ＩＮＮ）、フルニトラゼパム（ＩＮＮ）、フルラゼパム（ＩＮＮ）、ハラゼパム（ＩＮＮ）、ロラゼパム（ＩＮＮ）、ロルメタゼパム（ＩＮＮ）、マジンドール（ＩＮＮ）、メダゼパム（ＩＮＮ）、ミダゾラム（ＩＮＮ）、ニメタゼパム（ＩＮＮ）、ニトラゼパム（ＩＮＮ）、ノルダゼパム"
    # )
    # assert sds.sds_products[1].sds_section8_acgih_list[1].cas_number == "58-25-3"

    sds.sds_products[1].sds_section8_jsoh_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_jsoh_list) == 2
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_dust == "第2種粉塵 ; Class2"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[0].category_dust_respirable
        == "総粉じん ; Total"
    )
    assert sds.sds_products[1].sds_section8_jsoh_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_jsoh_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_jsoh_list[0].other == "other"
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_dust == "第3種粉塵 ; Class3"
    )
    assert (
        sds.sds_products[1].sds_section8_jsoh_list[1].category_dust_respirable
        == "その他 ; Other"
    )
    assert sds.sds_products[1].sds_section8_jsoh_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_jsoh_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_jsoh_list[1].other == "other"

    sds.sds_products[1].sds_section8_dnel_dmel_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[1].sds_section8_dnel_dmel_list) == 2
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_user
        == "消費者 ; Consumer DNEL"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_term == "Short-term"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_dust_route
        == "吸入 ; Inhalation"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[0].category_measurement
        == "Local"
    )
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].ppm == "300ppm"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].amount == "3mg"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[0].other == "other"
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_user
        == "その他 ; Other"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_term == "Long-term"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_dust_route
        == "経口 ; Oral"
    )
    assert (
        sds.sds_products[1].sds_section8_dnel_dmel_list[1].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].ppm == "500ppm"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].amount == "5mg"
    assert sds.sds_products[1].sds_section8_dnel_dmel_list[1].other == "other"

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "個体"
        assert section9.flash_point == "1000℃"
        assert section9.physical_condition == "粉末"
        assert section9.form == "粉末"
        assert section9.measurement_method == "COC"

    assert len(sds.sds_products[1].sds_section9_list) == 0

    assert sds.sds_section14.un_number == "1294|1299"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_2(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user: User,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_2.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_2.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2022, 1, 31)
    assert sds.revised_at == datetime.date(2022, 1, 31)
    assert sds.note == create_sdses_analisys_completed[0].note
    assert len(sds.sds_products) == 1
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name != ""
        assert len(sds_product.sds_section1_importers) == 0
        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "三井化学株式会社"
            assert manufacturer.address == "東京都港区東新橋一丁目5番2号"
            assert manufacturer.phone == "03-9999-9999"

    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_section8_list) == 0

    assert len(sds.sds_products) == 1
    assert sds.sds_products[0].name == "HDPE"

    assert sds.sds_products[0].sds_section2_label.bomb == False
    assert sds.sds_products[0].sds_section2_label.fire == False
    assert sds.sds_products[0].sds_section2_label.fire_circle == False
    assert sds.sds_products[0].sds_section2_label.gas == False
    assert sds.sds_products[0].sds_section2_label.toxic == False
    assert sds.sds_products[0].sds_section2_label.corrosion == False
    assert sds.sds_products[0].sds_section2_label.exclamation == False
    assert sds.sds_products[0].sds_section2_label.health == False
    assert sds.sds_products[0].sds_section2_label.environment == False
    assert sds.sds_products[0].sds_section2_label.signal_words == "なし"
    assert sds.sds_products[0].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[0].sds_section2_ghs.sds_product_id is not None
    assert sds.sds_products[0].sds_section2_ghs.explosives == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.flammable_gases == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.aerosols == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.gases_under_pressure == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.flammable_liquids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.flammable_solids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.self_reactive == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.self_heating == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.substances_and_mixtures == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_liquids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_solids == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.organic_peroxides == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.desensitized_explosives == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal == "イレギュラーデータ"
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "イレギュラーデータ"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "イレギュラーデータ"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "イレギュラーデータ"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "イレギュラーデータ"
    )
    assert sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation == "イレギュラーデータ"
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == "イレギュラーデータ"
    )
    assert sds.sds_products[0].sds_section2_ghs.respiratory_sensitization == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.carcinogenicity == "イレギュラーデータ"
    assert sds.sds_products[0].sds_section2_ghs.aspiration_hazard == "イレギュラーデータ"
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "イレギュラーデータ"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "イレギュラーデータ"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer == "イレギュラーデータ"
    )

    assert len(sds.sds_products[0].sds_section2_ghs_reproductive_toxicities) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[0].text
        == "イレギュラーデータ(イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ)"
    )
    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures[0].text
        == "イレギュラーデータ(イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ)"
    )
    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures[0].text
        == "イレギュラーデータ(イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ|イレギュラーデータ)"
    )

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert (
        sds.sds_products[0].sds_section3_list[1].material_name
        == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"  # noqa
    )
    assert sds.sds_products[0].sds_section3_list[1].concentration == "5% <"
    assert sds.sds_products[0].sds_section3_list[1].encs_number == "123-333|123-333"
    assert sds.sds_products[0].sds_section3_list[1].ishl_number == "123-333|123-333"
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "60-57-1"
    )

    assert (
        sds.sds_products[0].sds_section3_list[0].material_name
        == "砒素化合物及びこれを含有する製剤。ただし、次に掲げるものを除く。イ ゲルマニウム、セレン及び砒素から成るガラス状態の物質並びにこれを含有する製剤、ロ 砒化インジウム及びこれを含有する製剤、ハ 砒化ガリウム及びこれを含有する製剤、ニ メタンアルソン酸カルシウム及びこれを含有する製剤、ホ メタンアルソン酸鉄及びこれを含有する製剤"  # noqa
    )
    assert sds.sds_products[0].sds_section3_list[0].concentration == "20% <"
    assert sds.sds_products[0].sds_section3_list[0].encs_number == "123-333|123-333"
    assert sds.sds_products[0].sds_section3_list[0].ishl_number == "123-333|123-333"
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "58-36-6"
    )

    sds.sds_products[0].sds_section8_acgih_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section8_acgih_list) == 3
    assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
    assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "1ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "1mg>"
    assert sds.sds_products[0].sds_section8_acgih_list[0].other == "10cc"
    # assert (
    #     sds.sds_products[0].sds_section8_acgih_list[0].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_acgih_list[0].cas_number == "60-57-1"
    assert sds.sds_products[0].sds_section8_acgih_list[1].category == "TLV-STEL"
    assert sds.sds_products[0].sds_section8_acgih_list[1].ppm == "2ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[1].amount == "10mg<"
    assert sds.sds_products[0].sds_section8_acgih_list[1].other == "20cc"
    # assert (
    #     sds.sds_products[0].sds_section8_acgih_list[1].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_acgih_list[1].cas_number == "60-57-1"
    assert sds.sds_products[0].sds_section8_acgih_list[2].category == "C(Ceiling)"
    assert sds.sds_products[0].sds_section8_acgih_list[2].ppm == "3ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[2].amount == "100mg"
    assert sds.sds_products[0].sds_section8_acgih_list[2].other == "30ccc"
    # assert (
    #     sds.sds_products[0].sds_section8_acgih_list[2].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_acgih_list[2].cas_number == "60-57-1"

    sds.sds_products[0].sds_section8_jsoh_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 5
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
        == "許容濃度 ; Allowable Concentration"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust == "第1種粉塵 ; Class1"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
        == "吸入性粉じん ; Inhalant"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "1ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "1mg>"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "10cc"
    # assert (
    #     sds.sds_products[0].sds_section8_jsoh_list[0].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].cas_number == "60-57-1"
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_concentration
        == "許容濃度 ; Allowable Concentration"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_dust == "第2種粉塵 ; Class2"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_dust_respirable
        == "総粉じん ; Total"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[1].ppm == "2ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[1].amount == "10mg<"
    assert sds.sds_products[0].sds_section8_jsoh_list[1].other == "20cc"
    # assert (
    #     sds.sds_products[0].sds_section8_jsoh_list[1].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_jsoh_list[1].cas_number == "60-57-1"
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_dust == "第1種粉塵 ; Class1"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_dust_respirable
        == "吸入性粉じん ; Inhalant"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[2].ppm == "1ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[2].amount == "1mg>"
    assert sds.sds_products[0].sds_section8_jsoh_list[2].other == "10cc"
    # assert (
    #     sds.sds_products[0].sds_section8_jsoh_list[2].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_jsoh_list[2].cas_number == "60-57-1"
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[3].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[3].category_dust == "第2種粉塵 ; Class2"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[3].category_dust_respirable
        == "総粉じん ; Total"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[3].ppm == "2ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[3].amount == "10mg<"
    assert sds.sds_products[0].sds_section8_jsoh_list[3].other == "20cc"
    # assert (
    #     sds.sds_products[0].sds_section8_jsoh_list[3].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_jsoh_list[3].cas_number == "60-57-1"

    assert (
        sds.sds_products[0].sds_section8_jsoh_list[4].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[4].category_dust == "第3種粉塵 ; Class3"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[4].category_dust_respirable
        == "その他 ; Other"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[4].ppm == "3ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[4].amount == "100mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[4].other == "30ccc"
    # assert (
    #     sds.sds_products[0].sds_section8_jsoh_list[4].material_name
    #     == "ヘキサクロロエポキシオクタヒドロ－エンド、エキソ－ジメタノナフタレン（別名ディルドリン）；１，２，３，４，１０，１０－ヘキサクロロ－６，７－エポキシ－１，４，４ａ，５，６，７，８，８ａ－オクタヒドロ－エキソ－１，４－エンド－５，８－ジメタノナフタレン"
    # )
    # assert sds.sds_products[0].sds_section8_jsoh_list[4].cas_number == "60-57-1"

    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 1
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
        == "作業者 ; Worker"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term == "Long-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
        == "経皮 ; Dermal"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "1ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "1mg>"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "10cc"

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "気体"
        assert section9.flash_point == "50℃"
        assert section9.physical_condition == "気体"
        assert section9.form == "ガス状"
        assert section9.measurement_method == "COC"

    assert sds.sds_section14.un_number == "1299-2"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_3(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_3.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_3.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2020, 2, 29)
    assert sds.revised_at == datetime.date(2024, 2, 29)
    assert sds.note == create_sdses_analisys_completed[0].note
    assert len(sds.sds_products) == 1
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name != ""
        assert len(sds_product.sds_section1_importers) == 1
        for importer in sds_product.sds_section1_importers:
            assert importer.name == "TORAY"
            assert importer.address == "〒103-8666東京都中央区日本橋室町2-1-1日本橋三井タワー"
            assert (
                importer.phone
                == "0120-011-1111|0120-011-1111|0120-011-1111|0120-011-1111|0120-011-1111"
            )

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "TORAY"
            assert manufacturer.address == "〒103-8666東京都中央区日本橋室町2-1-1日本橋三井タワー"
            assert (
                manufacturer.phone
                == "0120-011-1111|0120-011-1111|0120-011-1111|0120-011-1111|0120-011-1111"
            )

    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_section8_list) == 0

    assert len(sds.sds_products) == 1
    assert sds.sds_products[0].name == "LDPE"

    assert sds.sds_products[0].sds_section2_label.bomb == True
    assert sds.sds_products[0].sds_section2_label.fire == False
    assert sds.sds_products[0].sds_section2_label.fire_circle == True
    assert sds.sds_products[0].sds_section2_label.gas == False
    assert sds.sds_products[0].sds_section2_label.corrosion == True
    assert sds.sds_products[0].sds_section2_label.toxic == False
    assert sds.sds_products[0].sds_section2_label.exclamation == True
    assert sds.sds_products[0].sds_section2_label.health == False
    assert sds.sds_products[0].sds_section2_label.environment == True
    assert sds.sds_products[0].sds_section2_label.signal_words == "警告 ; Warning"
    assert sds.sds_products[0].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[0].sds_section2_ghs.sds_product_id is not None
    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == "等級 1.6 ; Division 1.6|等級 1.4 ; Division 1.4|等級 1.2 ; Division 1.2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == "区分2 ; Category2|区分1 ; Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.aerosols == "-"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "-"
    assert sds.sds_products[0].sds_section2_ghs.gases_under_pressure == "-"
    assert sds.sds_products[0].sds_section2_ghs.flammable_liquids == "区分3 ; Category3"
    assert sds.sds_products[0].sds_section2_ghs.flammable_solids == "-"
    assert sds.sds_products[0].sds_section2_ghs.self_reactive == "-"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "-"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "-"
    assert sds.sds_products[0].sds_section2_ghs.self_heating == "-"
    assert sds.sds_products[0].sds_section2_ghs.substances_and_mixtures == "-"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_liquids == "区分3 ; Category3"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_solids == "-"
    assert sds.sds_products[0].sds_section2_ghs.organic_peroxides == "-"
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "-"
    assert sds.sds_products[0].sds_section2_ghs.desensitized_explosives == "-"
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral == "区分2 ; Category2"
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal == "区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分3 ; Category3"
    )
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours == "-"
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts == "-"
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists == "-"
    assert sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation == "-"
    assert sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation == "-"
    assert sds.sds_products[0].sds_section2_ghs.respiratory_sensitization == "-"
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "-"
    assert sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity == "-"
    assert sds.sds_products[0].sds_section2_ghs.carcinogenicity == "-"
    assert sds.sds_products[0].sds_section2_ghs.aspiration_hazard == "-"
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 ; Category1|区分3 ; Category3"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 ; Category1|区分3 ; Category3"
    )
    assert sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer == "-"

    assert len(sds.sds_products[0].sds_section2_ghs_reproductive_toxicities) == 1
    sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[0].text = "-(-)"
    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures) == 1
    sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures[0].text = "-(-)"
    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures) == 1
    sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures[0].text = "-(-)"

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert (
        sds.sds_products[0].sds_section3_list[0].material_name
        == "水素、アセチレン、エチレン、メタン、エタン、プロパン、ブタンその他の温度一五度、一気圧において気体である可燃性の物をいう。"
    )  # noqa
    assert sds.sds_products[0].sds_section3_list[0].concentration == "20% <"
    assert sds.sds_products[0].sds_section3_list[0].encs_number == "123-333|123-333"
    assert sds.sds_products[0].sds_section3_list[0].ishl_number == "123-333|123-333"
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "74-84-0"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[1].cas_number
        == "74-84-0"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[2].cas_number
        == "74-84-0"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[3].cas_number
        == "74-84-0"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[4].cas_number
        == "74-84-0"
    )

    assert sds.sds_products[0].sds_section3_list[1].material_name == "メタン"  # noqa
    assert sds.sds_products[0].sds_section3_list[1].concentration == "5% <"
    assert sds.sds_products[0].sds_section3_list[1].encs_number == "123-333|123-333"
    assert sds.sds_products[0].sds_section3_list[1].ishl_number == "123-333|123-333"
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "74-82-8"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[1].cas_number
        == "74-82-8"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[2].cas_number
        == "74-82-8"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[3].cas_number
        == "74-82-8"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[4].cas_number
        == "74-82-8"
    )

    assert len(sds.sds_products[0].sds_section8_acgih_list) == 0
    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 0
    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 0

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "気体"
        assert section9.flash_point == "50℃"
        assert section9.physical_condition == "気体"
        assert section9.form == "ガス状"
        assert section9.measurement_method == "COC"

    assert sds.sds_section14.un_number == "1294"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_4(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_4.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_4.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception
    assert r.status_code == 400
    response = r.json()
    assert response["filename_and_date"]["1"]["file_name"]["error_message"] == "値が空です"

    assert (
        response["section_1"]["1"]["manufacturer_phone_number_1"]["error_message"]
        == "値が空です"
    )

    assert response["section_3"]["1"]["chemical_name"]["error_message"] == "値が空です"
    assert response["section_3"]["1"]["concentration"]["error_message"] == "値が空です"
    assert response["section_3"]["1"]["cas_number_1"]["error_message"] == "値が空です"
    assert response["section_3"]["1"]["encs_number_1"]["error_message"] == "値が空です"
    assert response["section_3"]["1"]["ishl_number_1"]["error_message"] == "値が空です"

    assert response["section_3"]["2"]["chemical_name"]["error_message"] == "値が空です"
    assert response["section_3"]["2"]["concentration"]["error_message"] == "値が空です"
    assert response["section_3"]["2"]["cas_number_1"]["error_message"] == "値が空です"
    assert response["section_3"]["2"]["encs_number_1"]["error_message"] == "値が空です"
    assert response["section_3"]["2"]["ishl_number_1"]["error_message"] == "値が空です"

    assert response["section_9"]["1"]["appearance"]["error_message"] == "値が空です"
    assert response["section_9"]["1"]["flashPoint_1"]["error_message"] == "値が空です"
    assert response["section_9"]["1"]["physicalState"]["error_message"] == "値が空です"
    assert response["section_9"]["1"]["form"]["error_message"] == "値が空です"
    assert response["section_9"]["1"]["measurementMethod_1"]["error_message"] == "値が空です"

    assert response["section_14"]["1"]["unNumber"]["error_message"] == "値が空です"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_5(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_5.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_5.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    response = r.json()

    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2023, 1, 12)
    assert sds.revised_at == datetime.date(2023, 1, 12)
    assert sds.note == create_sdses_analisys_completed[0].note
    assert len(sds.sds_products) == 50
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name != ""
        assert len(sds_product.sds_section1_importers) == 1

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "株式会社やおきん"
            assert manufacturer.address == "〒130-0003 東京都墨田区横川5-3-2"
            assert manufacturer.phone == "03-5608-7233"

    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_products) == 50
    sds.sds_products.sort(key=lambda x: x.id)
    for i, product in enumerate(sds.sds_products):
        assert re.match(r"うまい棒[0-9]{0,1}", product.name)

        assert product.sds_section2_label.bomb is False
        assert product.sds_section2_label.fire is False
        assert product.sds_section2_label.fire_circle is False
        assert product.sds_section2_label.gas is False
        assert product.sds_section2_label.toxic is False
        assert product.sds_section2_label.corrosion is False
        assert product.sds_section2_label.exclamation is False
        assert product.sds_section2_label.health is False
        assert product.sds_section2_label.environment is False
        assert product.sds_section2_label.signal_words == "なし"
        assert product.sds_section2_ghs.sds_id is not None
        assert product.sds_section2_ghs.sds_product_id is not None
        assert product.sds_section2_ghs.explosives == "-"
        assert product.sds_section2_ghs.flammable_gases == "-"
        assert product.sds_section2_ghs.aerosols == "-"
        assert product.sds_section2_ghs.oxidizing_gases == "-"
        assert product.sds_section2_ghs.gases_under_pressure == "-"
        assert product.sds_section2_ghs.flammable_liquids == "-"
        assert product.sds_section2_ghs.flammable_solids == "-"
        assert product.sds_section2_ghs.self_reactive == "-"
        assert product.sds_section2_ghs.pyrophoric_liquids == "-"
        assert product.sds_section2_ghs.pyrophoric_solids == "-"
        assert product.sds_section2_ghs.self_heating == "-"
        assert product.sds_section2_ghs.substances_and_mixtures == "-"
        assert product.sds_section2_ghs.oxidizing_liquids == "-"
        assert product.sds_section2_ghs.oxidizing_solids == "-"
        assert product.sds_section2_ghs.organic_peroxides == "-"
        assert product.sds_section2_ghs.corrosive_to_metals == "-"
        assert product.sds_section2_ghs.desensitized_explosives == "-"
        assert product.sds_section2_ghs.acute_toxicity_oral == "-"
        assert product.sds_section2_ghs.acute_toxicity_dermal == "-"
        assert product.sds_section2_ghs.acute_toxicity_inhalation_gases == "-"
        assert product.sds_section2_ghs.acute_toxicity_inhalation_vapours == "-"
        assert product.sds_section2_ghs.acute_toxicity_inhalation_dusts == "-"
        assert product.sds_section2_ghs.acute_toxicity_inhalation_mists == "-"
        assert product.sds_section2_ghs.skin_corrosion_irritation == "-"
        assert product.sds_section2_ghs.serious_eye_damage_irritation == "-"
        assert product.sds_section2_ghs.respiratory_sensitization == "-"
        assert product.sds_section2_ghs.skin_sensitization == "-"
        assert product.sds_section2_ghs.germ_cell_mutagenicity == "-"
        assert product.sds_section2_ghs.carcinogenicity == "-"
        assert product.sds_section2_ghs.aspiration_hazard == "-"
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute == "-"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "-"
        )
        assert product.sds_section2_ghs.hazardous_to_the_ozone_layer == "-"

        assert len(sds.sds_products[0].sds_section2_ghs_reproductive_toxicities) == 1
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[0].text = "-(-)"
        assert len(sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures) == 1
        sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures[0].text = "-(-)"
        assert (
            len(sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures) == 1
        )
        sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures[
            0
        ].text = "-(-)"

        product.sds_section3_list.sort(key=lambda x: x.id)
        assert len(product.sds_section3_list) == 1
        for section3 in product.sds_section3_list:
            assert section3.material_name == "小麦粉"  # noqa
            assert section3.concentration == "80%"
            assert section3.encs_number == "-"
            assert section3.ishl_number == "-"
            assert len(section3.sds_section3_cas_list) == 1
            assert section3.sds_section3_cas_list[0].cas_number == "123-111-333"

        assert len(product.sds_section8_acgih_list) == 1
        assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
        assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "200ppm"
        assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "2mg"
        assert sds.sds_products[0].sds_section8_acgih_list[0].other == "other"
        # assert sds.sds_products[0].sds_section8_acgih_list[0].material_name == "小麦粉"
        # assert (
        #     sds.sds_products[0].sds_section8_acgih_list[0].cas_number == "123-111-333"
        # )

        assert len(product.sds_section8_jsoh_list) == 1
        assert (
            sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
            == "許容濃度 ; Allowable Concentration"
        )
        assert (
            sds.sds_products[0].sds_section8_jsoh_list[0].category_dust
            == "第1種粉塵 ; Class1"
        )
        assert (
            sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
            == "吸入性粉じん ; Inhalant"
        )
        assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "200ppm"
        assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "2mg"
        assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "other"
        # assert sds.sds_products[0].sds_section8_jsoh_list[0].material_name == "小麦粉"
        # assert sds.sds_products[0].sds_section8_jsoh_list[0].cas_number == "123-111-333"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        assert (
            sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
            == "作業者 ; Worker"
        )
        assert (
            sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term
            == "Long-term"
        )
        assert (
            sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
            == "経皮 ; Dermal"
        )
        assert (
            sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
            == "Systemic"
        )
        assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "200ppm"
        assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "2mg"
        assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "other"
        # assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_name == "小麦粉"
        # assert (
        #     sds.sds_products[0].sds_section8_dnel_dmel_list[0].cas_number
        #     == "123-111-333"
        # )

        assert len(product.sds_section3_list) == 1
        for section9 in sds.sds_products[0].sds_section9_list:
            assert section9.condition == "個体"
            assert section9.flash_point == "100℃"
            assert section9.physical_condition == "個体"
            assert section9.form == "個体"
            assert section9.measurement_method == "COC"

    assert (
        sds.sds_section14.un_number
        == "1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111|1111"
    )


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_6(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_6.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_6.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2022, 1, 1)
    assert sds.revised_at == datetime.date(2022, 1, 1)
    assert sds.note == create_sdses_analisys_completed[0].note
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_products) == 1
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name == "カラーボックス"
        assert len(sds_product.sds_section1_importers) == 1
        for importer in sds_product.sds_section1_importers:
            assert importer.name == "株式会社良品計画"
            assert importer.address == "東京都豊島区東池袋 4-26-3"
            assert (
                importer.phone
                == "03-1111-2222|03-3333-4444|03-5555-6666|03-7777-8888|03-9999-0000"
            )

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "株式会社良品計画"
            assert manufacturer.address == "東京都豊島区東池袋 4-26-3"
            assert (
                manufacturer.phone
                == "03-1111-2222|03-3333-4444|03-5555-6666|03-7777-8888|03-9999-0000"
            )

        assert len(sds_product.sds_section2_ghs_reproductive_toxicities) == 4
        sds_product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.text)
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1 ; Category1(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1A ; Category1A(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[2].text
            == "区分1B ; Category1B(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[3].text
            == "区分2 ; Category2(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )

        assert len(sds_product.sds_section2_ghs_toxicity_single_exposures) == 3
        sds_product.sds_section2_ghs_toxicity_single_exposures.sort(
            key=lambda x: x.text
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[1].text
            == "区分2 ; Category2(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[2].text
            == "区分3 ; Category3(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )

        sds_product.sds_section2_ghs_toxicity_repeated_exposures.sort(
            key=lambda x: x.text
        )
        assert len(sds_product.sds_section2_ghs_toxicity_repeated_exposures) == 2
        assert (
            sds_product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|麻酔性 ; Anesthetic Properties|麻酔作用 ; Anesthetic Effects|麻酔効果 ; Anesthetic Effect|骨化遅延 ; Ossification Delay|末梢神経系 ; Peripheral Nervous System)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_repeated_exposures[1].text
            == "区分2 ; Category2(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|麻酔性 ; Anesthetic Properties|麻酔作用 ; Anesthetic Effects|麻酔効果 ; Anesthetic Effect|骨化遅延 ; Ossification Delay|末梢神経系 ; Peripheral Nervous System)"
        )

    assert len(sds.sds_section8_list) == 0

    assert len(sds.sds_products) == 1
    assert sds.sds_products[0].name == "カラーボックス"

    assert sds.sds_products[0].sds_section2_label.bomb == True
    assert sds.sds_products[0].sds_section2_label.fire == True
    assert sds.sds_products[0].sds_section2_label.fire_circle == True
    assert sds.sds_products[0].sds_section2_label.gas == True
    assert sds.sds_products[0].sds_section2_label.toxic == True
    assert sds.sds_products[0].sds_section2_label.corrosion == True
    assert sds.sds_products[0].sds_section2_label.exclamation == True
    assert sds.sds_products[0].sds_section2_label.health == True
    assert sds.sds_products[0].sds_section2_label.environment == True
    assert sds.sds_products[0].sds_section2_label.signal_words == "警告 ; Warning"
    assert sds.sds_products[0].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[0].sds_section2_ghs.sds_product_id is not None
    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == "等級 1.1 ; Division 1.1|等級 1.2 ; Division 1.2|等級 1.3 ; Division 1.3|等級 1.4 ; Division 1.4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == "圧縮ガス ; Compressed gas|液化ガス ; Liquefied gas|深冷液化ガス ; Refrigerated liquefied gas|溶解ガス ; Dissolved gas"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == "タイプ A ; TypeA|タイプ B ; TypeB|タイプ C ; TypeC|タイプ D ; TypeD"
    )
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == "タイプ A ; TypeA|タイプ B ; TypeB|タイプ C ; TypeC|タイプ D ; TypeD"
    )
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分1C ; Category1C"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == "区分1 ; Category1|区分2 ; Category2|区分2A ; Category2A|区分2B ; Category2B"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B"
    )
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == "区分1 ; Category1"
    )

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.material_name)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert sds.sds_products[0].sds_section3_list[0].material_name == "食紅"  # noqa
    assert sds.sds_products[0].sds_section3_list[0].concentration == "100%"
    assert (
        sds.sds_products[0].sds_section3_list[0].encs_number
        == "1111|2222|3333|4444|5555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].ishl_number
        == "1111|2222|3333|4444|5555"
    )

    sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list.sort(
        key=lambda x: x.cas_number
    )
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "000-000-000"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[1].cas_number
        == "111-111-111"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[2].cas_number
        == "222-222-222"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[3].cas_number
        == "333-333-333"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[4].cas_number
        == "444-444-444"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[5].cas_number
        == "555-555-555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[6].cas_number
        == "666-666-666"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[7].cas_number
        == "777-777-777"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[8].cas_number
        == "888-888-888"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[9].cas_number
        == "999-999-999"
    )

    assert sds.sds_products[0].sds_section3_list[1].material_name == "高密度ポリエチレン"  # noqa
    assert sds.sds_products[0].sds_section3_list[1].concentration == "100%"
    assert (
        sds.sds_products[0].sds_section3_list[1].encs_number
        == "1111|2222|3333|4444|5555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].ishl_number
        == "1111|2222|3333|4444|5555"
    )

    sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list.sort(
        key=lambda x: x.cas_number
    )
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "000-000-000"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[1].cas_number
        == "111-111-111"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[2].cas_number
        == "222-222-222"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[3].cas_number
        == "333-333-333"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[4].cas_number
        == "444-444-444"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[5].cas_number
        == "555-555-555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[6].cas_number
        == "666-666-666"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[7].cas_number
        == "777-777-777"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[8].cas_number
        == "888-888-888"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[9].cas_number
        == "999-999-999"
    )

    sds.sds_products[0].sds_section8_acgih_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section8_acgih_list) == 3
    assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
    assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_acgih_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].cas_number == "444-444-444"
    assert sds.sds_products[0].sds_section8_acgih_list[1].category == "TLV-STEL"
    assert sds.sds_products[0].sds_section8_acgih_list[1].ppm == "300ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[1].amount == "3mg"
    assert sds.sds_products[0].sds_section8_acgih_list[1].other == "other"
    # assert sds.sds_products[0].sds_section8_acgih_list[1].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_acgih_list[1].cas_number == "555-555-555"
    assert sds.sds_products[0].sds_section8_acgih_list[2].category == "C(Ceiling)"
    assert sds.sds_products[0].sds_section8_acgih_list[2].ppm == "500ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[2].amount == "5mg"
    assert sds.sds_products[0].sds_section8_acgih_list[2].other == "other"
    # assert sds.sds_products[0].sds_section8_acgih_list[2].material_name == "食紅"
    # assert sds.sds_products[0].sds_section8_acgih_list[2].cas_number == "666-666-666"

    sds.sds_products[0].sds_section8_jsoh_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 3
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
        == "許容濃度 ; Allowable Concentration"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust == "第1種粉塵 ; Class1"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
        == "吸入性粉じん ; Inhalant"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].cas_number == "444-444-444"
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_dust == "第2種粉塵 ; Class2"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[1].category_dust_respirable
        == "総粉じん ; Total"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[1].ppm == "300ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[1].amount == "3mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[1].other == "other"
    # assert sds.sds_products[0].sds_section8_jsoh_list[1].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_jsoh_list[1].cas_number == "555-555-555"
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_dust == "第3種粉塵 ; Class3"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[2].category_dust_respirable
        == "その他 ; Other"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[2].ppm == "500ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[2].amount == "5mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[2].other == "other"
    # assert sds.sds_products[0].sds_section8_jsoh_list[2].material_name == "食紅"
    # assert sds.sds_products[0].sds_section8_jsoh_list[2].cas_number == "666-666-666"

    sds.sds_products[0].sds_section8_dnel_dmel_list.sort(key=lambda x: x.id)
    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 3
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
        == "作業者 ; Worker"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term == "Long-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
        == "経皮 ; Dermal"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "other"
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_name == "高密度ポリエチレン"
    # )
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[0].cas_number == "444-444-444"
    # )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[1].category_user
        == "消費者 ; Consumer DNEL"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[1].category_term == "Short-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[1].category_dust_route
        == "吸入 ; Inhalation"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[1].category_measurement
        == "Local"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[1].ppm == "300ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[1].amount == "3mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[1].other == "other"
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[1].material_name == "高密度ポリエチレン"
    # )
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[1].cas_number == "555-555-555"
    # )

    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[2].category_user
        == "その他 ; Other"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[2].category_term == "Long-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[2].category_dust_route
        == "経口 ; Oral"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[2].category_measurement
        == "Systemic"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[2].ppm == "500ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[2].amount == "5mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[2].other == "other"
    # assert sds.sds_products[0].sds_section8_dnel_dmel_list[2].material_name == "食紅"
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[2].cas_number == "666-666-666"
    # )

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "個体"
        assert section9.physical_condition == "個体"
        assert section9.form == "箱"
        assert section9.flash_point == "100℃|200℃|300℃|400℃|500℃"
        assert section9.measurement_method == "COC1|COC2|COC3|COC4|COC5"

    assert sds.sds_section14.un_number == "1234"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_7(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_7.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sdses_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_7.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    sds = crud.sds.get_sds(db=db, uuid=create_sdses_analisys_completed[0].uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 200
    assert sds.uuid == create_sdses_analisys_completed[0].uuid
    assert sds.name == create_sdses_analisys_completed[0].name
    assert sds.timestamp == create_sdses_analisys_completed[0].timestamp
    assert sds.company_id == create_sdses_analisys_completed[0].company_id
    assert sds.updated_by == create_sdses_analisys_completed[0].updated_by
    assert sds.status_id == StatusId.PROCESSED
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at
    assert sds.published_at == datetime.date(2022, 1, 1)
    assert sds.revised_at == datetime.date(2022, 1, 1)
    assert sds.note == create_sdses_analisys_completed[0].note
    assert sds.deleted_at == create_sdses_analisys_completed[0].deleted_at

    assert len(sds.sds_products) == 1
    for sds_product in sds.sds_products:
        assert sds_product.sds_id == create_sdses_analisys_completed[0].uuid
        assert sds_product.name == "カラーボックス"
        assert len(sds_product.sds_section1_importers) == 1
        for importer in sds_product.sds_section1_importers:
            assert importer.name == "株式会社良品計画"
            assert importer.address == "東京都豊島区東池袋 4-26-3"
            assert (
                importer.phone
                == "03-1111-2222|03-3333-4444|03-5555-6666|03-7777-8888|03-9999-0000"
            )

        assert len(sds_product.sds_section1_manufacturers) == 1
        for manufacturer in sds_product.sds_section1_manufacturers:
            assert manufacturer.name == "株式会社良品計画"
            assert manufacturer.address == "東京都豊島区東池袋 4-26-3"
            assert (
                manufacturer.phone
                == "03-1111-2222|03-3333-4444|03-5555-6666|03-7777-8888|03-9999-0000"
            )

        assert len(sds_product.sds_section2_ghs_reproductive_toxicities) == 4
        sds_product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.text)
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1 ; Category1(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[1].text
            == "区分1A ; Category1A(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[2].text
            == "区分1B ; Category1B(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )
        assert (
            sds_product.sds_section2_ghs_reproductive_toxicities[3].text
            == "区分2 ; Category2(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation|授乳影響 ; Lactation Effects|奇形 ; Malformations|体重減少 ; Weight Loss|水頭症 ; Hydrocephalus|骨化遅延 ; Ossification Delay|発生への影響 ; Developmental Effects)"
        )

        assert len(sds_product.sds_section2_ghs_toxicity_single_exposures) == 3
        sds_product.sds_section2_ghs_toxicity_single_exposures.sort(
            key=lambda x: x.text
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[1].text
            == "区分2 ; Category2(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_single_exposures[2].text
            == "区分3 ; Category3(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|神経系 ; Nervous System|中枢神経系 ; Central Nervous System|腎臓 ; Kidney|全身毒性 ; Systemic Toxicity|肝臓 ; Liver)"
        )

        sds_product.sds_section2_ghs_toxicity_repeated_exposures.sort(
            key=lambda x: x.text
        )
        assert len(sds_product.sds_section2_ghs_toxicity_repeated_exposures) == 2
        assert (
            sds_product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|麻酔性 ; Anesthetic Properties|麻酔作用 ; Anesthetic Effects|麻酔効果 ; Anesthetic Effect|骨化遅延 ; Ossification Delay|末梢神経系 ; Peripheral Nervous System)"
        )
        assert (
            sds_product.sds_section2_ghs_toxicity_repeated_exposures[1].text
            == "区分2 ; Category2(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung|気道刺激性 ; Respiratory Tract Irritation|麻酔性 ; Anesthetic Properties|麻酔作用 ; Anesthetic Effects|麻酔効果 ; Anesthetic Effect|骨化遅延 ; Ossification Delay|末梢神経系 ; Peripheral Nervous System)"
        )

    assert len(sds.sds_section8_list) == 0

    assert len(sds.sds_products) == 1
    assert sds.sds_products[0].name == "カラーボックス"
    assert sds.sds_products[0].sds_section2_ghs.sds_id is not None
    assert sds.sds_products[0].sds_section2_ghs.sds_product_id is not None
    assert sds.sds_products[0].sds_section2_label.bomb == True
    assert sds.sds_products[0].sds_section2_label.fire == True
    assert sds.sds_products[0].sds_section2_label.fire_circle == True
    assert sds.sds_products[0].sds_section2_label.gas == True
    assert sds.sds_products[0].sds_section2_label.toxic == True
    assert sds.sds_products[0].sds_section2_label.corrosion == True
    assert sds.sds_products[0].sds_section2_label.exclamation == True
    assert sds.sds_products[0].sds_section2_label.health == True
    assert sds.sds_products[0].sds_section2_label.environment == True
    assert sds.sds_products[0].sds_section2_label.signal_words == "危険(高温条件下)"

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == "等級 1.1 ; Division 1.1|等級 1.2 ; Division 1.2|等級 1.3 ; Division 1.3|等級 1.4 ; Division 1.4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == "圧縮ガス ; Compressed gas|液化ガス ; Liquefied gas|深冷液化ガス ; Refrigerated liquefied gas|溶解ガス ; Dissolved gas"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == "タイプ A ; TypeA|タイプ B ; TypeB|タイプ C ; TypeC|タイプ D ; TypeD"
    )
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "区分1 ; Category1"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == "タイプ A ; TypeA|タイプ B ; TypeB|タイプ C ; TypeC|タイプ D ; TypeD"
    )
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分1C ; Category1C"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == "区分1 ; Category1|区分2 ; Category2|区分2A ; Category2A|区分2B ; Category2B"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B"
    )
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "区分1 ; Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == "区分1 ; Category1|区分1A ; Category1A|区分1B ; Category1B|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == "区分1 ; Category1|区分2 ; Category2"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 ; Category1|区分2 ; Category2|区分3 ; Category3|区分4 ; Category4"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == "区分1 ; Category1"
    )

    sds.sds_products[0].sds_section3_list.sort(key=lambda x: x.material_name)
    assert len(sds.sds_products[0].sds_section3_list) == 2
    assert sds.sds_products[0].sds_section3_list[0].material_name == "食紅"  # noqa
    assert sds.sds_products[0].sds_section3_list[0].concentration == "100%"
    assert (
        sds.sds_products[0].sds_section3_list[0].encs_number
        == "1111|2222|3333|4444|5555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].ishl_number
        == "1111|2222|3333|4444|5555"
    )

    sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list.sort(
        key=lambda x: x.cas_number
    )
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "000-000-000"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[1].cas_number
        == "111-111-111"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[2].cas_number
        == "222-222-222"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[3].cas_number
        == "333-333-333"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[4].cas_number
        == "444-444-444"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[5].cas_number
        == "555-555-555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[6].cas_number
        == "666-666-666"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[7].cas_number
        == "777-777-777"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[8].cas_number
        == "888-888-888"
    )
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[9].cas_number
        == "999-999-999"
    )

    assert sds.sds_products[0].sds_section3_list[1].material_name == "高密度ポリエチレン"  # noqa
    assert sds.sds_products[0].sds_section3_list[1].concentration == "100%"
    assert (
        sds.sds_products[0].sds_section3_list[1].encs_number
        == "1111|2222|3333|4444|5555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].ishl_number
        == "1111|2222|3333|4444|5555"
    )

    sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list.sort(
        key=lambda x: x.cas_number
    )
    assert len(sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list) == 10
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[0].cas_number
        == "000-000-000"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[1].cas_number
        == "111-111-111"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[2].cas_number
        == "222-222-222"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[3].cas_number
        == "333-333-333"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[4].cas_number
        == "444-444-444"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[5].cas_number
        == "555-555-555"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[6].cas_number
        == "666-666-666"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[7].cas_number
        == "777-777-777"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[8].cas_number
        == "888-888-888"
    )
    assert (
        sds.sds_products[0].sds_section3_list[1].sds_section3_cas_list[9].cas_number
        == "999-999-999"
    )

    assert len(sds.sds_products[0].sds_section8_acgih_list) == 1
    assert sds.sds_products[0].sds_section8_acgih_list[0].category == "TLV-TWA"
    assert sds.sds_products[0].sds_section8_acgih_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_acgih_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_acgih_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_acgih_list[0].cas_number == "111-111-111"

    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 1
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_concentration
        == "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust == "第3種粉塵 ; Class3"
    )
    assert (
        sds.sds_products[0].sds_section8_jsoh_list[0].category_dust_respirable
        == "その他 ; Other"
    )
    assert sds.sds_products[0].sds_section8_jsoh_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_jsoh_list[0].other == "other"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].material_name == "高密度ポリエチレン"
    # assert sds.sds_products[0].sds_section8_jsoh_list[0].cas_number == "111-111-111"

    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 1
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_user
        == "消費者 ; Consumer DNEL"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_term == "Short-term"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_dust_route
        == "経口 ; Oral"
    )
    assert (
        sds.sds_products[0].sds_section8_dnel_dmel_list[0].category_measurement
        == "Local"
    )
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].ppm == "200ppm"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].amount == "2mg"
    assert sds.sds_products[0].sds_section8_dnel_dmel_list[0].other == "other"
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[0].material_name == "高密度ポリエチレン"
    # )
    # assert (
    #     sds.sds_products[0].sds_section8_dnel_dmel_list[0].cas_number == "111-111-111"
    # )

    assert len(sds.sds_products[0].sds_section9_list) == 1
    for section9 in sds.sds_products[0].sds_section9_list:
        assert section9.condition == "個体"
        assert section9.physical_condition == "個体"
        assert section9.form == "箱"
        assert section9.flash_point == "100℃|200℃|300℃|400℃|500℃"
        assert section9.measurement_method == "COC1|COC2|COC3|COC4|COC5"

    assert sds.sds_section14.un_number == "1234"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_admin_sds_status_id_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/status_id",
        json={
            "status_id": int(StatusId.COMPLETED),
        },
        headers=superuser_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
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
    create_sds_analisys_completed,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/status_id",
        json={
            "status_id": int(StatusId.COMPLETED),
        },
        headers=manager_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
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
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/status_id",
        json={
            "status_id": int(StatusId.COMPLETED),
        },
        headers=supervisor_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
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
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/status_id",
        json={
            "status_id": int(StatusId.COMPLETED),
        },
        headers=assistant_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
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
    create_sds_analisys_completed,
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_analisys_completed.uuid}/status_id",
        json={
            "status_id": int(StatusId.COMPLETED),
        },
        headers=normal_user_token_headers,
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
    if sds is None:
        raise Exception

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=superuser_token_headers,
    )

    assert r.status_code == 200

    sdses = db.query(Sds).filter(Sds.uuid == create_sds_analisys_completed.uuid).all()

    for sds in sdses:
        assert sds.deleted_at == datetime.datetime.now()


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_fail_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403
