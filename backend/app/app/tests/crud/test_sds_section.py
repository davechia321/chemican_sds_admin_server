from sqlalchemy.orm import Session

from app import crud, schemas


def test_create_product(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    crud.sds_section.create_product(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        obj_in=schemas.SdsProductCreate(
            sds_id=create_sds_analisys_cross_check_done.uuid,
            name="test",
            sds_section2_label=schemas.SdsSection2LabelCreate(
                sds_id=create_sds_analisys_cross_check_done.uuid,
                sds_product_id=0,
                id=0,
                bomb=True,
                fire=True,
                fire_circle=True,
                gas=True,
                toxic=True,
                corrosion=True,
                exclamation=True,
                health=True,
                environment=True,
                signal_words="",
                deleted_at=None,
            ),
            sds_section2_ghs=schemas.SdsSection2GhsCreate(
                id=0,
                sds_id=create_sds_analisys_cross_check_done.uuid,
                sds_product_id=0,
                deleted_at=None,
                explosives="-",
                flammable_gases="-",
                aerosols="-",
                oxidizing_gases="-",
                gases_under_pressure="-",
                flammable_liquids="-",
                flammable_solids="-",
                self_reactive="-",
                pyrophoric_liquids="-",
                pyrophoric_solids="-",
                self_heating="-",
                substances_and_mixtures="-",
                oxidizing_liquids="-",
                oxidizing_solids="-",
                organic_peroxides="-",
                corrosive_to_metals="-",
                desensitized_explosives="-",
                acute_toxicity_oral="-",
                acute_toxicity_dermal="-",
                acute_toxicity_inhalation_gases="-",
                acute_toxicity_inhalation_vapours="-",
                acute_toxicity_inhalation_dusts="-",
                acute_toxicity_inhalation_mists="-",
                skin_corrosion_irritation="-",
                serious_eye_damage_irritation="-",
                respiratory_sensitization="-",
                skin_sensitization="-",
                germ_cell_mutagenicity="-",
                carcinogenicity="-",
                aspiration_hazard="-",
                hazardous_to_the_aquatic_environment_acute="-",
                hazardous_to_the_aquatic_environment_long_term="-",
                hazardous_to_the_ozone_layer="-",
            ),
            sds_section2_ghs_reproductive_toxicities=[],
            sds_section2_ghs_toxicity_repeated_exposures=[],
            sds_section2_ghs_toxicity_single_exposures=[],
            sds_section3_list=[],
            sds_section9_list=[],
            sds_section1_manufacturers=[],
            sds_section1_importers=[],
            sds_section8_acgih_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_jsoh_list=[],
            sds_section15_list=[],
            deleted_at=None,
        ),
    )
    db.commit()

    sds_products = crud.sds_section.get_sds_products(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid
    )

    assert (
        len(sds_products) == len(create_sds_analisys_cross_check_done.sds_products) + 1
    )


def test_create_section2_reproductive_toxicity(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_toxicities = crud.sds_section.get_sds_section2_reproductive_toxicities(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_toxicities)
    crud.sds_section.create_section2_reproductive_toxicity(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_prouct_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    sds_toxicities = crud.sds_section.get_sds_section2_reproductive_toxicities(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(sds_toxicities) == prev + 1


def test_create_section2_single_exposure(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_exposures = crud.sds_section.get_sds_section2_single_exposures(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_exposures)
    crud.sds_section.create_section2_single_exposures(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_exposures = crud.sds_section.get_sds_section2_single_exposures(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_exposures) == prev + 1


def test_create_section2_repeated_exposure(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_exposures = crud.sds_section.get_sds_section2_repeated_exposures(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_exposures)
    crud.sds_section.create_section2_repeated_exposures(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_exposures = crud.sds_section.get_sds_section2_repeated_exposures(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_exposures) == prev + 1


def test_create_section3(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section3 = crud.sds_section.get_sds_section3(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section3)
    crud.sds_section.create_section3(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section3 = crud.sds_section.get_sds_section3(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section3) == prev + 1


def test_create_section3_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section3_cas = crud.sds_section.get_sds_section3_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section3_cas)
    crud.sds_section.create_section3_cas(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section3_id=create_sds_analisys_cross_check_done.sds_products[0]
        .sds_section3_list[0]
        .id,
    )
    db.commit()

    next_section3 = crud.sds_section.get_sds_section3_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section3) == prev + 1


def test_create_section8(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8 = crud.sds_section.get_sds_section8(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8)
    crud.sds_section.create_section8(
        db=db, sds_id=create_sds_analisys_cross_check_done.uuid,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_acgih(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_acgih = crud.sds_section.get_sds_section8_acgih(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_acgih)
    crud.sds_section.create_section8_acgih(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_acgih(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_acgih_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_acgih_material_list = crud.sds_section.get_sds_section8_acgih_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_acgih_material_list)
    crud.sds_section.create_section8_acgih_material(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_acgih_id=create_sds_analisys_cross_check_done.sds_products[0]
        .sds_section8_acgih_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_acgih_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_acgih_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_acgih_cas_list = crud.sds_section.get_sds_section8_acgih_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_acgih_cas_list)
    crud.sds_section.create_section8_acgih_cas(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_acgih_material_id=(
            create_sds_analisys_cross_check_done.sds_products[0]
            .sds_section8_acgih_list[0]
            .material_list[0]
            .id,
        ),
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_acgih_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section8_jsoh(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_jsoh = crud.sds_section.get_sds_section8_jsoh(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_jsoh)
    crud.sds_section.create_section8_jsoh(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_jsoh(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_jsoh_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_jsoh_material_list = crud.sds_section.get_sds_section8_jsoh_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_jsoh_material_list)
    crud.sds_section.create_section8_jsoh_material(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_jsoh_id=create_sds_analisys_cross_check_done.sds_products[0]
        .sds_section8_jsoh_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_jsoh_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_jsoh_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_jsoh_cas_list = crud.sds_section.get_sds_section8_jsoh_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_jsoh_cas_list)
    crud.sds_section.create_section8_jsoh_cas(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_jsoh_material_id=create_sds_analisys_cross_check_done.sds_products[
            0
        ]
        .sds_section8_jsoh_list[0]
        .material_list[0]
        .id,
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_jsoh_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section8_dnel_dmel(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel = crud.sds_section.get_sds_section8_dnel_dmel(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel)
    crud.sds_section.create_section8_dnel_dmel(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_dnel_dmel(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_dnel_dmel_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel_material_list = crud.sds_section.get_sds_section8_dnel_dmel_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel_material_list)
    crud.sds_section.create_section8_dnel_dmel_material(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_dnel_dmel_id=create_sds_analisys_cross_check_done.sds_products[0]
        .sds_section8_dnel_dmel_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_dnel_dmel_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_dnel_dmel_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel_cas_list = crud.sds_section.get_sds_section8_dnel_dmel_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel_cas_list)
    crud.sds_section.create_section8_dnel_dmel_cas(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section8_dnel_dmel_material_id=create_sds_analisys_cross_check_done.sds_products[
            0
        ]
        .sds_section8_dnel_dmel_list[0]
        .material_list[0]
        .id,
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_dnel_dmel_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section9(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section9 = crud.sds_section.get_sds_section9(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section9)
    crud.sds_section.create_section9(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section9 = crud.sds_section.get_sds_section9(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section9) == prev + 1


def test_create_section15(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    prev_section15 = crud.sds_section.get_sds_section15(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )
    prev = len(prev_section15)
    crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section15) == prev + 1


def test_create_section15_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    section15 = crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    crud.sds_section.create_section15_material(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section15_id=section15.id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15_material(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section15) == 2


def test_create_section15_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    teardown,
) -> None:
    section15 = crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_product_id=create_sds_analisys_cross_check_done.sds_products[0].id,
    )
    db.commit()

    material = crud.sds_section.create_section15_material(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section15_id=section15.id,
    )
    db.commit()

    crud.sds_section.create_section15_cas(
        db=db,
        sds_id=create_sds_analisys_cross_check_done.uuid,
        sds_section15_material_id=material.id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15_cas(
        db=db, uuid=create_sds_analisys_cross_check_done.uuid,
    )

    assert len(next_section15) == 2
