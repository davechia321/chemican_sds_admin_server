import pytest
from app import crud, schemas
from sqlalchemy.orm import Session


def test_material_parent_relationships_create_scenarios(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test all create scenarios for material parent relationships"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    
    # Use existing section3 from fixture and update it with materials
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    existing_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Existing Parent Material",
                    concentration="50%",
                    encs_number="E001",
                    ishl_number="I001",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=45.0,
                    concentration_max=55.0,
                    cas_list=[],
                )
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    existing_material_id = existing_section3[0].material_list[0].id

    # Test all create scenarios
    test_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Keep existing material
                schemas.SdsSection3MaterialUpdate(
                    id=existing_material_id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Existing Parent Material",
                    concentration="50%",
                    encs_number="E001",
                    ishl_number="I001",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=45.0,
                    concentration_max=55.0,
                    cas_list=[],
                ),
                # Scenario 1: New material referencing existing parent
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=existing_material_id,  # Reference existing parent
                    material_name="New Child of Existing Parent",
                    concentration="25%",
                    encs_number="E002",
                    ishl_number="I002",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=20.0,
                    concentration_max=30.0,
                    cas_list=[],
                ),
                # Scenario 2: New parent for new child (parent first)
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_material_id="new-parent-uuid",
                    material_name="New Parent Material",
                    concentration="30%",
                    encs_number="E003",
                    ishl_number="I003",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=25.0,
                    concentration_max=35.0,
                    cas_list=[],
                ),
                # Scenario 3: New child referencing new parent
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="new-parent-uuid",  # Reference new parent
                    material_name="New Child of New Parent",
                    concentration="15%",
                    encs_number="E004",
                    ishl_number="I004",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=10.0,
                    concentration_max=20.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()

    # Verify results
    result_section3 = test_section3[0]
    materials = result_section3.material_list
    
    # Find materials by name
    existing_parent = next(m for m in materials if m.material_name == "Existing Parent Material")
    child_of_existing = next(m for m in materials if m.material_name == "New Child of Existing Parent")
    new_parent = next(m for m in materials if m.material_name == "New Parent Material")
    child_of_new = next(m for m in materials if m.material_name == "New Child of New Parent")
    
    # Verify parent relationships
    assert existing_parent.parent_material_id is None  # Top level parent
    assert child_of_existing.parent_material_id == existing_parent.id  # References existing parent
    assert new_parent.parent_material_id is None  # Top level parent
    assert child_of_new.parent_material_id == new_parent.id  # References new parent


def test_impurity_parent_relationships_create_scenarios(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test all create scenarios for impurity parent relationships"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    
    # Use existing section3 from fixture and update it with impurity materials
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    existing_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[],
            impurity_list=[
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Existing Parent Impurity",
                    concentration="2%",
                    encs_number="IE001",
                    ishl_number="II001",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=1.5,
                    concentration_max=2.5,
                    cas_list=[],
                )
            ],
        )]
    )
    db.commit()
    existing_impurity_id = existing_section3[0].impurity_list[0].id

    # Test impurity parent scenarios
    test_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[],
            impurity_list=[
                # Keep existing impurity
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=existing_impurity_id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Existing Parent Impurity",
                    concentration="2%",
                    encs_number="IE001",
                    ishl_number="II001",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=1.5,
                    concentration_max=2.5,
                    cas_list=[],
                ),
                # New impurity referencing existing parent
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_impurity_material_id=existing_impurity_id,
                    material_name="New Child Impurity of Existing",
                    concentration="0.5%",
                    encs_number="IE002",
                    ishl_number="II002",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.3,
                    concentration_max=0.7,
                    cas_list=[],
                ),
                # New parent-child impurity pair
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_impurity_material_id="new-impurity-parent-uuid",
                    material_name="New Parent Impurity",
                    concentration="1%",
                    encs_number="IE003",
                    ishl_number="II003",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.8,
                    concentration_max=1.2,
                    cas_list=[],
                ),
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_impurity_material_id="new-impurity-parent-uuid",
                    material_name="New Child Impurity of New",
                    concentration="0.3%",
                    encs_number="IE004",
                    ishl_number="II004",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.1,
                    concentration_max=0.5,
                    cas_list=[],
                ),
            ],
        )]
    )
    db.commit()

    # Verify impurity parent relationships
    result_section3 = test_section3[0]
    impurities = result_section3.impurity_list
    
    existing_parent = next(i for i in impurities if i.material_name == "Existing Parent Impurity")
    child_of_existing = next(i for i in impurities if i.material_name == "New Child Impurity of Existing")
    new_parent = next(i for i in impurities if i.material_name == "New Parent Impurity")
    child_of_new = next(i for i in impurities if i.material_name == "New Child Impurity of New")
    
    assert existing_parent.parent_impurity_material_id is None
    assert child_of_existing.parent_impurity_material_id == existing_parent.id
    assert new_parent.parent_impurity_material_id is None
    assert child_of_new.parent_impurity_material_id == new_parent.id


def test_parent_relationship_updates(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test updating parent relationships - transitions between states"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    
    # Use existing section3 from fixture and create initial materials with various relationships
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    initial_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent A",
                    concentration="40%",
                    encs_number="PA",
                    ishl_number="PA",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent B",
                    concentration="30%",
                    encs_number="PB",
                    ishl_number="PB",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Child Material",
                    concentration="20%",
                    encs_number="CM",
                    ishl_number="CM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Standalone Material",
                    concentration="10%",
                    encs_number="SM",
                    ishl_number="SM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    materials = initial_section3[0].material_list
    parent_a_id = next(m for m in materials if m.material_name == "Parent A").id
    parent_b_id = next(m for m in materials if m.material_name == "Parent B").id
    child_id = next(m for m in materials if m.material_name == "Child Material").id
    standalone_id = next(m for m in materials if m.material_name == "Standalone Material").id
    
    # Update: Add parent relationships and change existing ones
    updated_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=initial_section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Keep parents as-is
                schemas.SdsSection3MaterialUpdate(
                    id=parent_a_id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent A",
                    concentration="40%",
                    encs_number="PA",
                    ishl_number="PA",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=parent_b_id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent B",
                    concentration="30%",
                    encs_number="PB",
                    ishl_number="PB",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Change: Child gets Parent A as parent
                schemas.SdsSection3MaterialUpdate(
                    id=child_id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=parent_a_id,  # Add existing parent
                    material_name="Child Material",
                    concentration="20%",
                    encs_number="CM",
                    ishl_number="CM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Change: Standalone gets Parent B as parent  
                schemas.SdsSection3MaterialUpdate(
                    id=standalone_id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=parent_b_id,  # Add existing parent
                    material_name="Standalone Material",
                    concentration="10%",
                    encs_number="SM",
                    ishl_number="SM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Add new material with new parent (temp UUID scenario)
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_material_id="new-parent-uuid",
                    material_name="New Parent C",
                    concentration="15%",
                    encs_number="PC",
                    ishl_number="PC",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Existing material gets new parent via temp UUID
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="new-parent-uuid",
                    material_name="Child of New Parent",
                    concentration="5%",
                    encs_number="CNP",
                    ishl_number="CNP",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    # Verify all transitions worked
    result_materials = updated_section3[0].material_list
    
    child_material = next(m for m in result_materials if m.material_name == "Child Material")
    standalone_material = next(m for m in result_materials if m.material_name == "Standalone Material")
    new_parent_c = next(m for m in result_materials if m.material_name == "New Parent C")
    child_of_new = next(m for m in result_materials if m.material_name == "Child of New Parent")
    
    # Verify transitions
    assert child_material.parent_material_id == parent_a_id  # Standalone -> Has parent
    assert standalone_material.parent_material_id == parent_b_id  # Standalone -> Has parent
    assert new_parent_c.parent_material_id is None  # New parent
    assert child_of_new.parent_material_id == new_parent_c.id  # New child references new parent


def test_parent_relationship_edge_cases(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test edge cases and complex scenarios"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    
    # Use existing section3 from fixture for testing clearing parent relationships
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Parent material
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_material_id="parent-uuid",
                    material_name="Parent Material",
                    concentration="50%",
                    encs_number="P1",
                    ishl_number="P1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Child material
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="parent-uuid",
                    material_name="Child Material",
                    concentration="25%",
                    encs_number="C1",
                    ishl_number="C1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    # Get IDs
    materials = section3[0].material_list
    parent_material = next(m for m in materials if m.material_name == "Parent Material")
    child_material = next(m for m in materials if m.material_name == "Child Material")
    
    # Verify initial relationship
    assert child_material.parent_material_id == parent_material.id
    
    # Update: Clear parent relationship
    cleared_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                schemas.SdsSection3MaterialUpdate(
                    id=parent_material.id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent Material",
                    concentration="50%",
                    encs_number="P1",
                    ishl_number="P1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                # Clear parent relationship by setting both fields to None/null
                schemas.SdsSection3MaterialUpdate(
                    id=child_material.id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=None,  # Clear parent
                    temp_parent_material_id=None,  # Clear temp parent
                    material_name="Child Material - Now Standalone",
                    concentration="25%",
                    encs_number="C1",
                    ishl_number="C1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    # Verify parent relationship was cleared
    updated_materials = cleared_section3[0].material_list
    updated_child = next(m for m in updated_materials if "Now Standalone" in m.material_name)
    assert updated_child.parent_material_id is None


def test_mixed_material_and_impurity_parents(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test complex scenario with both materials and impurities having parent relationships"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    
    # Use existing section3 from fixture for mixed material and impurity testing
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Material parent-child chain
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_material_id="mat-parent-uuid",
                    material_name="Material Parent",
                    concentration="60%",
                    encs_number="MP",
                    ishl_number="MP",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="mat-parent-uuid",
                    material_name="Material Child",
                    concentration="30%",
                    encs_number="MC",
                    ishl_number="MC",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[
                # Impurity parent-child chain
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_impurity_material_id="imp-parent-uuid",
                    material_name="Impurity Parent",
                    concentration="5%",
                    encs_number="IP",
                    ishl_number="IP",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_impurity_material_id="imp-parent-uuid",
                    material_name="Impurity Child",
                    concentration="2%",
                    encs_number="IC",
                    ishl_number="IC",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=35.0,
                    concentration_max=45.0,
                    cas_list=[],
                ),
            ],
        )]
    )
    db.commit()
    
    # Verify both material and impurity relationships work simultaneously
    result_section3 = section3[0]
    
    # Check material relationships
    materials = result_section3.material_list
    mat_parent = next(m for m in materials if m.material_name == "Material Parent")
    mat_child = next(m for m in materials if m.material_name == "Material Child")
    assert mat_parent.parent_material_id is None
    assert mat_child.parent_material_id == mat_parent.id
    
    # Check impurity relationships
    impurities = result_section3.impurity_list
    imp_parent = next(i for i in impurities if i.material_name == "Impurity Parent")
    imp_child = next(i for i in impurities if i.material_name == "Impurity Child")
    assert imp_parent.parent_impurity_material_id is None
    assert imp_child.parent_impurity_material_id == imp_parent.id


def test_material_parent_cleanup_on_deletion(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test that child materials have their parent_material_id cleared when parent is deleted"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    # Create parent-child material relationships
    initial_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Parent material
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_material_id="parent-temp-uuid",
                    material_name="Parent Material To Delete",
                    concentration="50%",
                    encs_number="PTD",
                    ishl_number="PTD",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=45.0,
                    concentration_max=55.0,
                    cas_list=[],
                ),
                # Child material 1
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="parent-temp-uuid",
                    material_name="Child Material 1",
                    concentration="25%",
                    encs_number="CM1",
                    ishl_number="CM1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=20.0,
                    concentration_max=30.0,
                    cas_list=[],
                ),
                # Child material 2
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_material_id="parent-temp-uuid",
                    material_name="Child Material 2",
                    concentration="15%",
                    encs_number="CM2",
                    ishl_number="CM2",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=10.0,
                    concentration_max=20.0,
                    cas_list=[],
                ),
                # Independent material (should not be affected)
                schemas.SdsSection3MaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Independent Material",
                    concentration="10%",
                    encs_number="IM",
                    ishl_number="IM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=5.0,
                    concentration_max=15.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    # Verify initial relationships are established
    materials = initial_section3[0].material_list
    parent_material = next(m for m in materials if m.material_name == "Parent Material To Delete")
    child1 = next(m for m in materials if m.material_name == "Child Material 1")
    child2 = next(m for m in materials if m.material_name == "Child Material 2")
    independent = next(m for m in materials if m.material_name == "Independent Material")
    
    # Verify parent relationships are established
    assert parent_material.parent_material_id is None
    assert child1.parent_material_id == parent_material.id
    assert child2.parent_material_id == parent_material.id
    assert independent.parent_material_id is None
    
    # Now delete the parent material (mark as deleted)
    from datetime import datetime
    deletion_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=initial_section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[
                # Mark parent as deleted
                schemas.SdsSection3MaterialUpdate(
                    id=parent_material.id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent Material To Delete",
                    concentration="50%",
                    encs_number="PTD",
                    ishl_number="PTD",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=45.0,
                    concentration_max=55.0,
                    deleted_at=datetime.utcnow(),  # Mark as deleted
                    cas_list=[],
                ),
                # Keep children unchanged
                schemas.SdsSection3MaterialUpdate(
                    id=child1.id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=parent_material.id,  # This should be cleared by cleanup
                    material_name="Child Material 1",
                    concentration="25%",
                    encs_number="CM1",
                    ishl_number="CM1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=20.0,
                    concentration_max=30.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=child2.id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_material_id=parent_material.id,  # This should be cleared by cleanup
                    material_name="Child Material 2",
                    concentration="15%",
                    encs_number="CM2",
                    ishl_number="CM2",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=10.0,
                    concentration_max=20.0,
                    cas_list=[],
                ),
                schemas.SdsSection3MaterialUpdate(
                    id=independent.id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Independent Material",
                    concentration="10%",
                    encs_number="IM",
                    ishl_number="IM",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=5.0,
                    concentration_max=15.0,
                    cas_list=[],
                ),
            ],
            impurity_list=[],
        )]
    )
    db.commit()
    
    # Verify cleanup: child materials should have parent_material_id cleared
    final_materials = deletion_section3[0].material_list
    final_child1 = next(m for m in final_materials if m.material_name == "Child Material 1")
    final_child2 = next(m for m in final_materials if m.material_name == "Child Material 2")
    final_independent = next(m for m in final_materials if m.material_name == "Independent Material")
    final_parent = next(m for m in final_materials if m.material_name == "Parent Material To Delete")
    
    # Verify cleanup occurred
    assert final_child1.parent_material_id is None  # Should be cleared
    assert final_child2.parent_material_id is None  # Should be cleared
    assert final_independent.parent_material_id is None  # Should remain None
    assert final_parent.deleted_at is not None  # Should be marked as deleted


def test_impurity_parent_cleanup_on_deletion(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    """Test that child impurities have their parent_impurity_material_id cleared when parent is deleted"""
    
    # Get the actual product ID from the fixture
    actual_product_id = create_sds_second_check_done.sds_products[0].id
    existing_section3_id = create_sds_second_check_done.sds_products[0].sds_section3.id
    
    # Create parent-child impurity relationships
    initial_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=existing_section3_id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[],
            impurity_list=[
                # Parent impurity
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_impurity_material_id="imp-parent-uuid",
                    material_name="Parent Impurity To Delete",
                    concentration="3%",
                    encs_number="PITD",
                    ishl_number="PITD",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=2.5,
                    concentration_max=3.5,
                    cas_list=[],
                ),
                # Child impurity 1
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_impurity_material_id="imp-parent-uuid",
                    material_name="Child Impurity 1",
                    concentration="1%",
                    encs_number="CI1",
                    ishl_number="CI1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.8,
                    concentration_max=1.2,
                    cas_list=[],
                ),
                # Child impurity 2
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    temp_parent_impurity_material_id="imp-parent-uuid",
                    material_name="Child Impurity 2",
                    concentration="0.5%",
                    encs_number="CI2",
                    ishl_number="CI2",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.3,
                    concentration_max=0.7,
                    cas_list=[],
                ),
                # Independent impurity (should not be affected)
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Independent Impurity",
                    concentration="0.2%",
                    encs_number="II",
                    ishl_number="II",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.1,
                    concentration_max=0.3,
                    cas_list=[],
                ),
            ],
        )]
    )
    db.commit()
    
    # Verify initial relationships
    impurities = initial_section3[0].impurity_list
    parent_impurity = next(i for i in impurities if i.material_name == "Parent Impurity To Delete")
    child1 = next(i for i in impurities if i.material_name == "Child Impurity 1")
    child2 = next(i for i in impurities if i.material_name == "Child Impurity 2")
    independent = next(i for i in impurities if i.material_name == "Independent Impurity")
    
    assert parent_impurity.parent_impurity_material_id is None
    assert child1.parent_impurity_material_id == parent_impurity.id
    assert child2.parent_impurity_material_id == parent_impurity.id
    assert independent.parent_impurity_material_id is None
    
    # Now delete the parent impurity (mark as deleted)
    from datetime import datetime
    deletion_section3 = crud.sds_section.update_section3(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=[schemas.SdsSection3Update(
            id=initial_section3[0].id,
            sds_id=create_sds_second_check_done.uuid,
            sds_product_id=actual_product_id,
            composition_id=100,
            synonyms=[],
            aliases=[],
            chemical_properties=[],
            material_list=[],
            impurity_list=[
                # Mark parent as deleted
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=parent_impurity.id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Parent Impurity To Delete",
                    concentration="3%",
                    encs_number="PITD",
                    ishl_number="PITD",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=2.5,
                    concentration_max=3.5,
                    deleted_at=datetime.utcnow(),  # Mark as deleted
                    cas_list=[],
                ),
                # Keep children unchanged
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=child1.id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_impurity_material_id=parent_impurity.id,  # This should be cleared by cleanup
                    material_name="Child Impurity 1",
                    concentration="1%",
                    encs_number="CI1",
                    ishl_number="CI1",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.8,
                    concentration_max=1.2,
                    cas_list=[],
                ),
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=child2.id,
                    sds_id=create_sds_second_check_done.uuid,
                    parent_impurity_material_id=parent_impurity.id,  # This should be cleared by cleanup
                    material_name="Child Impurity 2",
                    concentration="0.5%",
                    encs_number="CI2",
                    ishl_number="CI2",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.3,
                    concentration_max=0.7,
                    cas_list=[],
                ),
                schemas.SdsSection3ImpurityMaterialUpdate(
                    id=independent.id,
                    sds_id=create_sds_second_check_done.uuid,
                    material_name="Independent Impurity",
                    concentration="0.2%",
                    encs_number="II",
                    ishl_number="II",
                    is_stated=True,
                    concentration_inequality_sign=0,
                    concentration_unit="%",
                    concentration_min=0.1,
                    concentration_max=0.3,
                    cas_list=[],
                ),
            ],
        )]
    )
    db.commit()
    
    # Verify cleanup: child impurities should have parent_impurity_material_id cleared
    final_impurities = deletion_section3[0].impurity_list
    final_child1 = next(i for i in final_impurities if i.material_name == "Child Impurity 1")
    final_child2 = next(i for i in final_impurities if i.material_name == "Child Impurity 2")
    final_independent = next(i for i in final_impurities if i.material_name == "Independent Impurity")
    final_parent = next(i for i in final_impurities if i.material_name == "Parent Impurity To Delete")
    
    # Verify cleanup occurred
    assert final_child1.parent_impurity_material_id is None  # Should be cleared
    assert final_child2.parent_impurity_material_id is None  # Should be cleared
    assert final_independent.parent_impurity_material_id is None  # Should remain None
    assert final_parent.deleted_at is not None  # Should be marked as deleted
