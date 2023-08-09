import traceback
from typing import Any

from fastapi import APIRouter, Depends, Form
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.models.user import User
from app import schemas


router = APIRouter()


@router.post("/{sds_id}/product", response_model=schemas.SdsProductCreate)
def create_sdses_product(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = Form(...),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        product = crud.sds_section.get_sds_product(
            db=db,
            id=sds_product_id,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section15=True,
        )
        sds_in = schemas.sds_product.SdsProductCreate(
            name="追加された製品",
            sds_id=sds_id,
            deleted_at=None,
            sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                sds_id=sds_id,
                sds_product_id=0,
                bomb=product.sds_section2_label.bomb,
                fire=product.sds_section2_label.fire,
                fire_circle=product.sds_section2_label.fire_circle,
                gas=product.sds_section2_label.gas,
                toxic=product.sds_section2_label.toxic,
                corrosion=product.sds_section2_label.corrosion,
                exclamation=product.sds_section2_label.exclamation,
                health=product.sds_section2_label.health,
                environment=product.sds_section2_label.environment,
                signal_words=product.sds_section2_label.signal_words,
            ),
            sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                sds_id=sds_id,
                sds_product_id=0,
                deleted_at=None,
                explosives=product.sds_section2_ghs.explosives,
                flammable_gases=product.sds_section2_ghs.flammable_gases,
                aerosols=product.sds_section2_ghs.aerosols,
                oxidizing_gases=product.sds_section2_ghs.oxidizing_gases,
                gases_under_pressure=product.sds_section2_ghs.gases_under_pressure,
                flammable_liquids=product.sds_section2_ghs.flammable_liquids,
                flammable_solids=product.sds_section2_ghs.flammable_solids,
                self_reactive=product.sds_section2_ghs.self_reactive,
                pyrophoric_liquids=product.sds_section2_ghs.pyrophoric_liquids,
                pyrophoric_solids=product.sds_section2_ghs.pyrophoric_solids,
                self_heating=product.sds_section2_ghs.self_heating,
                substances_and_mixtures=product.sds_section2_ghs.substances_and_mixtures,
                oxidizing_liquids=product.sds_section2_ghs.oxidizing_liquids,
                oxidizing_solids=product.sds_section2_ghs.oxidizing_solids,
                organic_peroxides=product.sds_section2_ghs.organic_peroxides,
                corrosive_to_metals=product.sds_section2_ghs.corrosive_to_metals,
                desensitized_explosives=product.sds_section2_ghs.desensitized_explosives,
                acute_toxicity_oral=product.sds_section2_ghs.acute_toxicity_oral,
                acute_toxicity_dermal=product.sds_section2_ghs.acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=product.sds_section2_ghs.acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=product.sds_section2_ghs.acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=product.sds_section2_ghs.skin_corrosion_irritation,
                serious_eye_damage_irritation=product.sds_section2_ghs.serious_eye_damage_irritation,
                respiratory_sensitization=product.sds_section2_ghs.respiratory_sensitization,
                skin_sensitization=product.sds_section2_ghs.skin_sensitization,
                germ_cell_mutagenicity=product.sds_section2_ghs.germ_cell_mutagenicity,
                carcinogenicity=product.sds_section2_ghs.carcinogenicity,
                aspiration_hazard=product.sds_section2_ghs.aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
            ),
            sds_section2_ghs_reproductive_toxicities=[
                schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                    id=None, sds_id=sds_id, sds_product_id=0, text=toxicity.text,
                )
                for toxicity in product.sds_section2_ghs_reproductive_toxicities
            ],
            sds_section2_ghs_toxicity_repeated_exposures=[
                schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                    id=None, sds_id=sds_id, sds_product_id=0, text=toxicity.text,
                )
                for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
            ],
            sds_section2_ghs_toxicity_single_exposures=[
                schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                    id=None, sds_id=sds_id, sds_product_id=0, text=toxicity.text,
                )
                for toxicity in product.sds_section2_ghs_toxicity_single_exposures
            ],
            sds_section3_list=[
                schemas.sds_section3.SdsSection3Create(
                    id=section3.id,
                    sds_id=sds_id,
                    material_name=section3.material_name,
                    concentration=section3.concentration,
                    encs_number=section3.encs_number,
                    ishl_number=section3.ishl_number,
                    concentration_inequarity_sign_min=section3.concentration_inequarity_sign_min,
                    concentration_inequarity_sign_max=section3.concentration_inequarity_sign_max,
                    concentration_unit=section3.concentration_unit,
                    concentration_min=section3.concentration_min,
                    concentration_max=section3.concentration_max,
                    sds_section3_cas_list=[
                        schemas.sds_section3.SdsSection3CasCreate(
                            id=None,
                            sds_id=sds_id,
                            sds_section3_id=None,
                            cas_number=cas.cas_number,
                            deleted_at=None,
                        )
                        for cas in section3.sds_section3_cas_list
                    ],
                )
                for section3 in product.sds_section3.material_list
            ],
            sds_section1_importers=[
                schemas.sds_section1.SdsSection1ImporterCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                )
                for importer in product.sds_section1_importers
            ],
            sds_section1_manufacturers=[
                schemas.sds_section1.SdsSection1ManufacturerCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                )
                for manufacturer in product.sds_section1_manufacturers
            ],
            sds_section8_jsoh_list=[
                schemas.sds_section8.SdsSection8JSOHCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=None,
                    category_concentration=section8.category_concentration,
                    category_dust=section8.category_dust,
                    category_dust_respirable=section8.category_dust_respirable,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                            id=None,
                            sds_id=None,
                            sds_section8_jsoh_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section8.SdsSection8JSOHCasCreate(
                                    id=None,
                                    sds_id=None,
                                    sds_section8_jsoh_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in product.sds_section8_jsoh_list
            ],
            sds_section8_dnel_dmel_list=[
                schemas.sds_section8.SdsSection8DNELDMELCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=None,
                    category_user=section8.category_user,
                    category_term=section8.category_term,
                    category_dust_route=section8.category_dust_route,
                    category_measurement=section8.category_measurement,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                            id=None,
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in product.sds_section8_dnel_dmel_list
            ],
            sds_section8_acgih_list=[
                schemas.sds_section8.SdsSection8ACGIHCreate(
                    sds_id=sds_id,
                    sds_product_id=None,
                    category=section8.category,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                            sds_id=None,
                            sds_section8_acgih_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                    id=None,
                                    sds_id=None,
                                    sds_section8_acgih_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in product.sds_section8_acgih_list
            ],
            sds_section9_list=[
                schemas.sds_section9.SdsSection9Create(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=0,
                    condition=section9.condition,
                    flash_point=section9.flash_point,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    measurement_method=section9.measurement_method,
                    flash_point_list=[
                        schemas.sds_section9.SdsSection9FlashPointCreate(
                            id=0,
                            sds_id=sds_id,
                            sds_section9_id=0,
                            flash_point=flash_point.flash_point,
                            flash_point_unit=flash_point.flash_point_unit,
                            flash_point_min=flash_point.flash_point_min,
                            flash_point_max=flash_point.flash_point_max,
                            flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                            flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                            measurement_method=flash_point.measurement_method,
                            deleted_at=flash_point.deleted_at,
                        )
                        for flash_point in section9.flash_point_list
                    ],
                    boiling_point_list=[
                        schemas.sds_section9.SdsSection9BoilingPointCreate(
                            id=0,
                            sds_id=sds_id,
                            sds_section9_id=0,
                            boiling_point=boiling_point.boiling_point,
                            boiling_point_unit=boiling_point.boiling_point_unit,
                            boiling_point_min=boiling_point.boiling_point_min,
                            boiling_point_max=boiling_point.boiling_point_max,
                            boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                            boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                            measurement_method=boiling_point.measurement_method,
                            deleted_at=boiling_point.deleted_at,
                        )
                        for boiling_point in section9.boiling_point_list
                    ],
                )
                for section9 in product.sds_section9_list
            ],
            sds_section15_list=[
                schemas.sds_section15.SdsSection15Create(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=0,
                    law=section15.law,
                    applicable=section15.applicable,
                    regulation1=section15.regulation1,
                    regulation2=section15.regulation2,
                    regulation3=section15.regulation3,
                    regulation4=section15.regulation4,
                    regulation5=section15.regulation5,
                    material_list=[
                        schemas.sds_section15.SdsSection15MaterialCreate(
                            id=None,
                            sds_id=sds_id,
                            sds_section15_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section15.SdsSection15CasCreate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section15_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section15.material_list
                    ],
                )
                for section15 in product.sds_section15_list
            ],
        )

        product = crud.sds_section.create_product(db=db, sds_id=sds_id, obj_in=sds_in)

        res = jsonable_encoder(
            schemas.sds_product.SdsProductCreate(
                id=product.id,
                name="追加された製品",
                sds_id=sds_id,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                    id=product.sds_section2_label.id,
                    sds_id=sds_id,
                    sds_product_id=product.sds_section2_label.sds_product_id,
                    bomb=product.sds_section2_label.bomb,
                    fire=product.sds_section2_label.fire,
                    fire_circle=product.sds_section2_label.fire_circle,
                    gas=product.sds_section2_label.gas,
                    toxic=product.sds_section2_label.toxic,
                    corrosion=product.sds_section2_label.corrosion,
                    exclamation=product.sds_section2_label.exclamation,
                    health=product.sds_section2_label.health,
                    environment=product.sds_section2_label.environment,
                    signal_words=product.sds_section2_label.signal_words,
                ),
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    id=product.sds_section2_ghs.id,
                    sds_id=sds_id,
                    sds_product_id=product.sds_section2_ghs.sds_product_id,
                    deleted_at=None,
                    explosives=product.sds_section2_ghs.explosives,
                    flammable_gases=product.sds_section2_ghs.flammable_gases,
                    aerosols=product.sds_section2_ghs.aerosols,
                    oxidizing_gases=product.sds_section2_ghs.oxidizing_gases,
                    gases_under_pressure=product.sds_section2_ghs.gases_under_pressure,
                    flammable_liquids=product.sds_section2_ghs.flammable_liquids,
                    flammable_solids=product.sds_section2_ghs.flammable_solids,
                    self_reactive=product.sds_section2_ghs.self_reactive,
                    pyrophoric_liquids=product.sds_section2_ghs.pyrophoric_liquids,
                    pyrophoric_solids=product.sds_section2_ghs.pyrophoric_solids,
                    self_heating=product.sds_section2_ghs.self_heating,
                    substances_and_mixtures=product.sds_section2_ghs.substances_and_mixtures,
                    oxidizing_liquids=product.sds_section2_ghs.oxidizing_liquids,
                    oxidizing_solids=product.sds_section2_ghs.oxidizing_solids,
                    organic_peroxides=product.sds_section2_ghs.organic_peroxides,
                    corrosive_to_metals=product.sds_section2_ghs.corrosive_to_metals,
                    desensitized_explosives=product.sds_section2_ghs.desensitized_explosives,
                    acute_toxicity_oral=product.sds_section2_ghs.acute_toxicity_oral,
                    acute_toxicity_dermal=product.sds_section2_ghs.acute_toxicity_dermal,
                    acute_toxicity_inhalation_gases=product.sds_section2_ghs.acute_toxicity_inhalation_gases,
                    acute_toxicity_inhalation_vapours=product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                    acute_toxicity_inhalation_dusts=product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                    acute_toxicity_inhalation_mists=product.sds_section2_ghs.acute_toxicity_inhalation_mists,
                    skin_corrosion_irritation=product.sds_section2_ghs.skin_corrosion_irritation,
                    serious_eye_damage_irritation=product.sds_section2_ghs.serious_eye_damage_irritation,
                    respiratory_sensitization=product.sds_section2_ghs.respiratory_sensitization,
                    skin_sensitization=product.sds_section2_ghs.skin_sensitization,
                    germ_cell_mutagenicity=product.sds_section2_ghs.germ_cell_mutagenicity,
                    carcinogenicity=product.sds_section2_ghs.carcinogenicity,
                    aspiration_hazard=product.sds_section2_ghs.aspiration_hazard,
                    hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                    hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                    hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        id=toxicity.id,
                        sds_id=toxicity.sds_id,
                        sds_product_id=toxicity.sds_product_id,
                        text=toxicity.text,
                    )
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        id=toxicity.id,
                        sds_id=toxicity.sds_id,
                        sds_product_id=toxicity.sds_product_id,
                        text=toxicity.text,
                    )
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        id=toxicity.id,
                        sds_id=toxicity.sds_id,
                        sds_product_id=toxicity.sds_product_id,
                        text=toxicity.text,
                    )
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                sds_section3_list=[
                    schemas.sds_section3.SdsSection3Create(
                        id=section3.id,
                        sds_id=sds_id,
                        sds_product_id=section3.sds_product_id,
                        material_name=section3.material_name,
                        concentration=section3.concentration,
                        encs_number=section3.encs_number,
                        ishl_number=section3.ishl_number,
                        concentration_inequarity_sign_min=section3.concentration_inequarity_sign_min,
                        concentration_inequarity_sign_max=section3.concentration_inequarity_sign_max,
                        concentration_unit=section3.concentration_unit,
                        concentration_min=section3.concentration_min,
                        concentration_max=section3.concentration_max,
                        sds_section3_cas_list=[
                            schemas.sds_section3.SdsSection3CasCreate(
                                id=section3.id,
                                sds_id=sds_id,
                                sds_section3_id=cas.sds_section3_id,
                                cas_number=cas.cas_number,
                                deleted_at=None,
                            )
                            for cas in section3.sds_section3_cas_list
                        ],
                    )
                    for section3 in product.sds_section3.material_list
                ],
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        id=importer.id,
                        sds_id=importer.sds_id,
                        sds_product_id=importer.sds_product_id,
                        name=importer.name,
                        address=importer.address,
                        phone=importer.phone,
                        email=importer.email,
                    )
                    for importer in product.sds_section1_importers
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        id=manufacturer.id,
                        sds_id=manufacturer.sds_id,
                        sds_product_id=manufacturer.sds_product_id,
                        name=manufacturer.name,
                        address=manufacturer.address,
                        phone=manufacturer.phone,
                        email=manufacturer.email,
                    )
                    for manufacturer in product.sds_section1_manufacturers
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        id=section8.id,
                        sds_id=section8.sds_id,
                        sds_product_id=section8.sds_product_id,
                        category_concentration=section8.category_concentration,
                        category_dust=section8.category_dust,
                        category_dust_respirable=section8.category_dust_respirable,
                        concentration=section8.concentration,
                        concentration_note=section8.concentration_note,
                        concentration_unit=section8.concentration_unit,
                        amount=section8.amount,
                        amount_note=section8.amount_note,
                        amount_unit=section8.amount_unit,
                        other=section8.other,
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                id=material.id,
                                sds_id=material.sds_id,
                                sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                                material_name=material.material_name,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        id=cas.id,
                                        sds_id=cas.sds_id,
                                        sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                                        cas_number=cas.cas_number,
                                    )
                                    for cas in material.cas_list
                                ],
                            )
                            for material in section8.material_list
                        ],
                    )
                    for section8 in product.sds_section8_jsoh_list
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        id=section8.id,
                        sds_id=section8.sds_id,
                        sds_product_id=section8.sds_product_id,
                        category_user=section8.category_user,
                        category_term=section8.category_term,
                        category_dust_route=section8.category_dust_route,
                        category_measurement=section8.category_measurement,
                        concentration=section8.concentration,
                        concentration_note=section8.concentration_note,
                        concentration_unit=section8.concentration_unit,
                        amount=section8.amount,
                        amount_note=section8.amount_note,
                        amount_unit=section8.amount_unit,
                        other=section8.other,
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                id=material.id,
                                sds_id=material.sds_id,
                                sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                                material_name=material.material_name,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        id=cas.id,
                                        sds_id=cas.sds_id,
                                        sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                                        cas_number=cas.cas_number,
                                    )
                                    for cas in material.cas_list
                                ],
                            )
                            for material in section8.material_list
                        ],
                    )
                    for section8 in product.sds_section8_dnel_dmel_list
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        id=section8.id,
                        sds_id=section8.sds_id,
                        sds_product_id=section8.sds_product_id,
                        category=section8.category,
                        concentration=section8.concentration,
                        concentration_note=section8.concentration_note,
                        concentration_unit=section8.concentration_unit,
                        amount=section8.amount,
                        amount_note=section8.amount_note,
                        amount_unit=section8.amount_unit,
                        other=section8.other,
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                id=material.id,
                                sds_id=material.sds_id,
                                sds_section8_acgih_id=material.sds_section8_acgih_id,
                                material_name=material.material_name,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        id=cas.id,
                                        sds_id=cas.sds_id,
                                        sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                                        cas_number=cas.cas_number,
                                    )
                                    for cas in material.cas_list
                                ],
                            )
                            for material in section8.material_list
                        ],
                    )
                    for section8 in product.sds_section8_acgih_list
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        id=section9.id,
                        sds_id=section9.sds_id,
                        sds_product_id=section9.sds_product_id,
                        condition=section9.condition,
                        flash_point=section9.flash_point,
                        physical_condition=section9.physical_condition,
                        form=section9.form,
                        measurement_method=section9.measurement_method,
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                id=flash_point.id,
                                sds_id=flash_point.sds_id,
                                sds_section9_id=flash_point.sds_section9_id,
                                flash_point=flash_point.flash_point,
                                flash_point_unit=flash_point.flash_point_unit,
                                flash_point_min=flash_point.flash_point_min,
                                flash_point_max=flash_point.flash_point_max,
                                flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                                flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                                measurement_method=flash_point.measurement_method,
                                deleted_at=flash_point.deleted_at,
                            )
                            for flash_point in section9.flash_point_list
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                id=boiling_point.id,
                                sds_id=boiling_point.sds_id,
                                sds_section9_id=boiling_point.sds_section9_id,
                                boiling_point=boiling_point.boiling_point,
                                boiling_point_unit=boiling_point.boiling_point_unit,
                                boiling_point_min=boiling_point.boiling_point_min,
                                boiling_point_max=boiling_point.boiling_point_max,
                                boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                                boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                                measurement_method=boiling_point.measurement_method,
                                deleted_at=boiling_point.deleted_at,
                            )
                            for boiling_point in section9.boiling_point_list
                        ],
                    )
                    for section9 in product.sds_section9_list
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        id=section15.id,
                        sds_id=section15.sds_id,
                        sds_product_id=section15.sds_product_id,
                        law=section15.law,
                        applicable=section15.applicable,
                        regulation1=section15.regulation1,
                        regulation2=section15.regulation2,
                        regulation3=section15.regulation3,
                        regulation4=section15.regulation4,
                        regulation5=section15.regulation5,
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                id=material.id,
                                sds_id=material.sds_id,
                                sds_section15_id=material.sds_section15_id,
                                material_name=material.material_name,
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(
                                        id=cas.id,
                                        sds_id=cas.sds_id,
                                        sds_section15_material_id=cas.sds_section15_material_id,
                                        cas_number=cas.cas_number,
                                    )
                                    for cas in material.cas_list
                                ],
                            )
                            for material in section15.material_list
                        ],
                    )
                    for section15 in product.sds_section15_list
                ],
            )
        )

        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section1/importer",
    response_model=schemas.SdsSection1ImporterCreate,
)
def create_sdses_section1_importer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        importer = crud.sds_section.create_section1_importers(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection1ImporterCreate(
                id=importer.id,
                sds_id=importer.sds_id,
                sds_product_id=importer.sds_product_id,
                name=importer.name,
                phone=importer.phone,
                address=importer.address,
                email=importer.email,
                deleted_at=importer.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section1/manufacturer",
    response_model=schemas.SdsSection1ManufacturerCreate,
)
def create_sdses_section1_manufacturer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        manufacturer = crud.sds_section.create_section1_manufacturers(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection1ManufacturerCreate(
                id=manufacturer.id,
                sds_id=manufacturer.sds_id,
                sds_product_id=manufacturer.sds_product_id,
                name=manufacturer.name,
                phone=manufacturer.phone,
                address=manufacturer.address,
                email=manufacturer.email,
                deleted_at=manufacturer.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/reproductive/toxicity",
    response_model=schemas.SdsSection2GhsReproductiveToxicityCreate,
)
def create_sdses_section2_reproductive_toxicity(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        toxicity = crud.sds_section.create_section2_reproductive_toxicity(
            db=db, sds_id=sds_id, sds_prouct_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection2GhsReproductiveToxicityCreate(
                id=toxicity.id,
                sds_id=toxicity.sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
                created_at=toxicity.created_at,
                updated_at=toxicity.updated_at,
                deleted_at=toxicity.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/single/exposure",
    response_model=schemas.SdsSection2GhsToxicitySingleExposureUpdate,
)
def create_sdses_section2_ghs_single_exposure(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        exposure = crud.sds_section.create_section2_single_exposures(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection2GhsToxicitySingleExposureCreate(
                id=exposure.id,
                sds_id=exposure.sds_id,
                sds_product_id=exposure.sds_product_id,
                text=exposure.text,
                created_at=exposure.created_at,
                updated_at=exposure.updated_at,
                deleted_at=exposure.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/repeated/exposure",
    response_model=schemas.SdsSection2GhsToxicityRepeatedExposureUpdate,
)
def create_sdses_section2_ghs_repeated_exposure(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        exposure = crud.sds_section.create_section2_repeated_exposures(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection2GhsToxicityRepeatedExposureCreate(
                id=exposure.id,
                sds_id=exposure.sds_id,
                sds_product_id=exposure.sds_product_id,
                text=exposure.text,
                created_at=exposure.created_at,
                updated_at=exposure.updated_at,
                deleted_at=exposure.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section3",
    response_model=schemas.SdsSection3Create,
)
def create_sdses_section3(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section3 = crud.sds_section.create_section3(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection3Create(
                id=section3.id,
                sds_id=section3.sds_id,
                sds_product_id=section3.sds_product_id,
                material_name=section3.material_name,
                concentration=section3.concentration,
                encs_number=section3.encs_number,
                ishl_number=section3.ishl_number,
                concentration_inequarity_sign_min=section3.concentration_inequarity_sign_min,
                concentration_inequarity_sign_max=section3.concentration_inequarity_sign_max,
                concentration_unit=section3.concentration_unit,
                concentration_min=section3.concentration_min,
                concentration_max=section3.concentration_max,
                sds_section3_cas_list=[],
                created_at=section3.created_at,
                updated_at=section3.updated_at,
                deleted_at=section3.deleted_at,
            )
        )
        print(section3.sds_product_id)
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section3/{sds_section3_id}/cas",
    response_model=schemas.SdsSection3CasCreate,
)
def create_sdses_section3_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_section3_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section3_cas(
            db=db, sds_id=sds_id, sds_section3_id=sds_section3_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection3CasCreate(
                id=cas.id,
                sds_id=cas.sds_id,
                sds_section3_id=cas.sds_section3_id,
                cas_number=cas.cas_number,
                created_at=cas.created_at,
                updated_at=cas.updated_at,
                deleted_at=cas.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/section8", response_model=schemas.SdsSection8Create,
)
def create_sdses_section8(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8(db=db, sds_id=sds_id)
        res = jsonable_encoder(
            schemas.SdsSection8Create(
                id=section8.id,
                sds_id=section8.sds_id,
                skin_protection=section8.skin_protection,
                created_at=section8.created_at,
                updated_at=section8.updated_at,
                deleted_at=section8.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih",
    response_model=schemas.SdsSection8ACGIHCreate,
)
def create_sdses_section8_acgih(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_acgih(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8ACGIHCreate(
                id=section8.id,
                sds_id=section8.sds_id,
                sds_product_id=section8.sds_product_id,
                category=section8.category,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                material_list=[],
                created_at=section8.created_at,
                updated_at=section8.updated_at,
                deleted_at=section8.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_acgih_id}/material",
    response_model=schemas.SdsSection8ACGIHMaterialCreate,
)
def create_sdses_section8_acgih_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_acgih_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_acgih_material(
            db=db, sds_id=sds_id, sds_section8_acgih_id=section8_acgih_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8ACGIHMaterialCreate(
                id=material.id,
                sds_id=material.sds_id,
                sds_section8_acgih_id=material.sds_section8_acgih_id,
                material_name=material.material_name,
                cas_list=[],
                created_at=material.created_at,
                updated_at=material.updated_at,
                deleted_at=material.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_acgih_id}/material/{material_id}/cas",
    response_model=schemas.SdsSection8ACGIHCasCreate,
)
def create_sdses_section8_acgih_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_acgih_cas(
            db=db, sds_id=sds_id, sds_section8_acgih_material_id=material_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8ACGIHCasCreate(
                id=cas.id,
                sds_id=cas.sds_id,
                sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                cas_number=cas.cas_number,
                created_at=cas.created_at,
                updated_at=cas.updated_at,
                deleted_at=cas.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh",
    response_model=schemas.SdsSection8JSOHCreate,
)
def create_sdses_section8_jsoh(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_jsoh(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8JSOHCreate(
                id=section8.id,
                sds_id=section8.sds_id,
                sds_product_id=section8.sds_product_id,
                category_concentration=section8.category_concentration,
                category_dust=section8.category_dust,
                category_dust_respirable=section8.category_dust_respirable,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                material_list=[],
                created_at=section8.created_at,
                updated_at=section8.updated_at,
                deleted_at=section8.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_jsoh_id}/material",
    response_model=schemas.SdsSection8JSOHMaterialCreate,
)
def create_sdses_section8_jsoh_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_jsoh_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_jsoh_material(
            db=db, sds_id=sds_id, sds_section8_jsoh_id=section8_jsoh_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8JSOHMaterialCreate(
                id=material.id,
                sds_id=material.sds_id,
                sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                material_name=material.material_name,
                cas_list=[],
                created_at=material.created_at,
                updated_at=material.updated_at,
                deleted_at=material.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_jsoh_id}/material/{material_id}/cas",
    response_model=schemas.SdsSection8JSOHCasCreate,
)
def create_sdses_section8_jsoh_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_jsoh_cas(
            db=db, sds_id=sds_id, sds_section8_jsoh_material_id=material_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8JSOHCasCreate(
                id=cas.id,
                sds_id=cas.sds_id,
                sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                cas_number=cas.cas_number,
                created_at=cas.created_at,
                updated_at=cas.updated_at,
                deleted_at=cas.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel",
    response_model=schemas.SdsSection8DNELDMELCreate,
)
def create_sdses_section8_dnel_dmel(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_dnel_dmel(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8DNELDMELCreate(
                id=section8.id,
                sds_id=section8.sds_id,
                sds_product_id=section8.sds_product_id,
                category_user=section8.category_user,
                category_term=section8.category_term,
                category_dust_route=section8.category_dust_route,
                category_measurement=section8.category_measurement,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                material_list=[],
                created_at=section8.created_at,
                updated_at=section8.updated_at,
                deleted_at=section8.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_dnel_dmel_id}/material",
    response_model=schemas.SdsSection8DNELDMELMaterialCreate,
)
def create_sdses_section8_dnel_dmel_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_dnel_dmel_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_dnel_dmel_material(
            db=db, sds_id=sds_id, sds_section8_dnel_dmel_id=section8_dnel_dmel_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8DNELDMELMaterialCreate(
                id=material.id,
                sds_id=material.sds_id,
                sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                material_name=material.material_name,
                cas_list=[],
                created_at=material.created_at,
                updated_at=material.updated_at,
                deleted_at=material.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_dnel_dmel_id}/material/{material_id}/cas",
    response_model=schemas.SdsSection8DNELDMELCasCreate,
)
def create_sdses_section8_dnel_dmel_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_dnel_dmel_cas(
            db=db, sds_id=sds_id, sds_section8_dnel_dmel_material_id=material_id,
        )
        res = jsonable_encoder(
            schemas.SdsSection8DNELDMELCasCreate(
                id=cas.id,
                sds_id=cas.sds_id,
                sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                cas_number=cas.cas_number,
                created_at=cas.created_at,
                updated_at=cas.updated_at,
                deleted_at=cas.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section9",
    response_model=schemas.SdsSection9Create,
)
def create_sdses_section9(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section9 = crud.sds_section.create_section9(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id
        )
        res = jsonable_encoder(
            schemas.SdsSection9Create(
                id=section9.id,
                sds_id=section9.sds_id,
                sds_product_id=section9.sds_product_id,
                condition=section9.condition,
                flash_point=section9.flash_point,
                physical_condition=section9.physical_condition,
                form=section9.form,
                measurement_method=section9.measurement_method,
                material_list=[],
                created_at=section9.created_at,
                updated_at=section9.updated_at,
                deleted_at=section9.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15",
    response_model=schemas.SdsSection15Create,
)
def create_sdses_section15(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    applicable: int = Form(default=0),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section15 = crud.sds_section.create_section15(
            db=db,
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            applicable=bool(applicable),
        )

        res = jsonable_encoder(
            schemas.SdsSection15Create(
                id=section15.id,
                sds_id=section15.sds_id,
                sds_product_id=section15.sds_product_id,
                law=section15.law,
                regulation1=section15.regulation1,
                regulation2=section15.regulation2,
                regulation3=section15.regulation3,
                regulation4=section15.regulation4,
                regulation5=section15.regulation5,
                applicable=section15.applicable,
                material_list=[],
                created_at=section15.created_at,
                updated_at=section15.updated_at,
                deleted_at=section15.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15/{sds_section15_id}/material",
    response_model=schemas.SdsSection15MaterialCreate,
)
def create_sdses_section15_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section15_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section15_material(
            db=db, sds_id=sds_id, sds_section15_id=sds_section15_id
        )
        res = jsonable_encoder(
            schemas.SdsSection15MaterialCreate(
                id=material.id,
                sds_id=material.sds_id,
                sds_section15_id=material.sds_section15_id,
                material_name=material.material_name,
                cas_list=[],
                created_at=material.created_at,
                updated_at=material.updated_at,
                deleted_at=material.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15/{sds_section15_id}/material/{sds_section15_material_id}/cas",
    response_model=schemas.SdsSection15CasCreate,
)
def create_sdses_section15_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section15_id: int = 0,
    sds_section15_material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section15_cas(
            db=db, sds_id=sds_id, sds_section15_material_id=sds_section15_material_id
        )
        res = jsonable_encoder(
            schemas.SdsSection15CasCreate(
                id=cas.id,
                sds_id=cas.sds_id,
                sds_section15_material_id=cas.sds_section15_material_id,
                cas_number=cas.cas_number,
                created_at=cas.created_at,
                updated_at=cas.updated_at,
                deleted_at=cas.deleted_at,
            )
        )
        db.commit()

        return JSONResponse(content=res, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{product_id}")
def delete_sdses_product(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_product(
            db=db, id=product_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section1/importer/{section1_id}",)
def delete_sdses_section1_importer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section1_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section1_importers(
            db=db, id=section1_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section1/manufacturer/{section1_id}",
)
def delete_sdses_section1_manufacturer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section1_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section1_manufacturers(
            db=db, id=section1_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/reproductive/toxicity/{toxicity_id}",
)
def delete_sdses_section2_reproductive_toxicity(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    toxicity_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section2_reproductive_toxicity(
            db=db, id=toxicity_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/single/exposure/{toxicity_id}",
)
def delete_sdses_section2_ghs_single_exposure(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    toxicity_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section2_single_exposures(
            db=db, id=toxicity_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section2/ghs/repeated/exposure/{toxicity_id}",
)
def delete_sdses_section2_ghs_repeated_exposure(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    toxicity_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section2_repeated_exposures(
            db=db, id=toxicity_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section3/{section3_id}",)
def delete_sdses_section3(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section3_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section3(
            db=db, id=section3_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/section8/{section8_id}",)
def delete_sdses_section8(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    section8_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8(db=db, id=section8_id)

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_id}",)
def delete_sdses_section8_acgih(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_acgih(
            db=db, id=section8_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_acgih_id}/material/{material_id}",
)
def delete_sdses_section8_acgih_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_acgih_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_acgih_material(
            db=db, id=material_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_id}",)
def delete_sdses_section8_jsoh(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_jsoh(
            db=db, id=section8_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_jsoh_id}/material/{material_id}",
)
def delete_sdses_section8_jsoh_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_jsoh_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_jsoh_material(
            db=db, id=material_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_id}",)
def delete_sdses_section8_dnel_dmel(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_dnel_dmel(
            db=db, id=section8_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_dnel_dmel_id}/material/{material_id}",
)
def delete_sdses_section8_dnel_dmel_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_dnel_dmel_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section8_dnel_dmel_material(
            db=db, id=material_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section9/{section9_id}",)
def delete_sdses_section9(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section9_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section9(
            db=db, id=section9_id,
        )
        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{sds_id}/product/{sds_product_id}/section15/{section15_id}",)
def delete_sdses_section15(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section15_id: int = 0,
    applicable: int = Form(default=0),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section15(
            db=db, id=section15_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{sds_id}/product/{sds_product_id}/section15/{sds_section15_id}/material/{material_id}",
)
def delete_sdses_section15_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section15_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.sds_section.delete_section15_material(
            db=db, id=material_id,
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)
