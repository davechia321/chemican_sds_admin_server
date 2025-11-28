from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock
import pytest
import uuid

from app import crud, schemas
from app.constant.enum import PlanId, RoleId, OktaGroupId, StatusId, SignalWordId, Section2GHSItemId, Section2GHSCategoryId
from app.core.config import settings
from app.tests.utils.utils import random_email

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list, status.HTTP_200_OK, id="admin_success"),
        pytest.param(OktaGroupId.MANAGER.id_list, status.HTTP_403_FORBIDDEN, id="manager_forbidden"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list, status.HTTP_403_FORBIDDEN, id="supervisor_forbidden"),
        pytest.param(OktaGroupId.ASSISTANT.id_list, status.HTTP_403_FORBIDDEN, id="assistant_forbidden"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="no_group_forbidden"),
    ],
)
def test_export_company_sdses_by_role(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    okta_group_id,
    expected_status,
    mocker,
) -> None:
    """管理者権限のテスト: 管理者のみがエクスポートできることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    # テスト対象企業を作成
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社テスト",
        customer_id="test_customer",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)

    # テスト対象企業のユーザーを作成（SDSのcreated_by/updated_by用）
    user_uuid = str(uuid.uuid4())
    user_email = random_email()
    test_user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="テスト",
        last_name="ユーザー",
        middle_name="",
        email=user_email,
        password="password123",
        company_id=company_uuid,
        role_id=RoleId.USER_EDITOR,
        phone="03-2222-2222",
        position="担当者",
        is_active=True,
    )
    crud.user.create(db, obj_in=test_user_in)

    # SDSを作成
    sds_uuid = str(uuid.uuid4())
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        name="テストSDS",
        replaced_name="テストSDS",
        timestamp=1234567890,
        created_by=user_uuid,
        updated_by=user_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        note="テストメモ",
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="テスト製品",
                sds_id=sds_uuid,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="なし",
                    signal_word_id=SignalWordId.NONE.value,
                ),
                sds_section2_list=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[],
                ),
                sds_section1_importers=[],
                sds_section1_manufacturers=[],
                sds_section9_list=[],
            ),
        ],
        sds_section8=schemas.sds_section8.SdsSection8Create(
            id=0,
            sds_id=sds_uuid,
            skin_protection="あり",
            protective_equipment_of_skin="REQUIRED",
        ),
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=sds_uuid,
            un_number="",
            un_number_list=[],
        ),
    )
    crud.sds.create(db, obj_in=sds_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    # is_group_userのモック: okta_group_idにADMINグループが含まれているかチェック
    is_admin_group = any(gid in OktaGroupId.ADMIN.id_list for gid in okta_group_id)
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=is_admin_group,
    )

    # requestsモジュールのpostメソッドをモック
    mock_response = Mock()
    mock_response.raise_for_status = Mock()
    mocker.patch("requests.post", return_value=mock_response)

    # エクスポートAPIを呼び出し
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "ja",
            "user_email": user_email,
        },
    )

    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_export_company_sdses_success(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    """正常系テスト: 複数のSDSをエクスポートできることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    # テスト対象企業を作成
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社テスト",
        customer_id="test_customer",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)

    # テスト対象企業のユーザーを作成
    user_uuid = str(uuid.uuid4())
    user_email = random_email()
    test_user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="テスト",
        last_name="ユーザー",
        middle_name="",
        email=user_email,
        password="password123",
        company_id=company_uuid,
        role_id=RoleId.USER_EDITOR,
        phone="03-2222-2222",
        position="担当者",
        is_active=True,
    )
    crud.user.create(db, obj_in=test_user_in)

    # 複数のSDSを作成
    sds_uuids = []
    for i in range(3):
        sds_uuid = str(uuid.uuid4())
        sds_uuids.append(sds_uuid)
        sds_in = schemas.sds.SdsCreate(
            id=0,
            uuid=sds_uuid,
            company_id=company_uuid,
            name=f"テストSDS_{i+1}",
            replaced_name=f"テストSDS_{i+1}",
            timestamp=1234567890 + i,
            created_by=user_uuid,
            updated_by=user_uuid,
            status_id=StatusId.SECOND_CHECK_DONE,
            note="テストメモ",
            admin_note="管理者用メモ",
            sds_products=[
                schemas.sds_product.SdsProductCreate(
                    name=f"テスト製品_{i+1}",
                    sds_id=sds_uuid,
                    sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        bomb=False,
                        fire=False,
                        fire_circle=False,
                        gas=False,
                        toxic=False,
                        corrosion=False,
                        exclamation=False,
                        health=False,
                        environment=False,
                        signal_words="なし",
                        signal_word_id=SignalWordId.NONE.value,
                    ),
                    sds_section2_list=[],
                    sds_section3=schemas.sds_section3.SdsSection3Create(
                        id=0,
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        composition_id=0,
                        synonyms=[],
                        aliases=[],
                        chemical_properties=[],
                        material_list=[],
                    ),
                    sds_section1_importers=[],
                    sds_section1_manufacturers=[],
                    sds_section9_list=[],
                ),
            ],
            sds_section8=schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=sds_uuid,
                skin_protection="あり",
                protective_equipment_of_skin="REQUIRED",
            ),
            sds_section14=schemas.sds_section14.SdsSection14Create(
                sds_id=sds_uuid,
                un_number="",
                un_number_list=[],
            ),
        )
        crud.sds.create(db, obj_in=sds_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=True,
    )

    # requestsモジュールのpostメソッドをモック
    mock_response = Mock()
    mock_response.raise_for_status = Mock()
    mock_post = mocker.patch("requests.post", return_value=mock_response)

    # エクスポートAPIを呼び出し
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "ja",
            "user_email": user_email,
        },
    )

    assert r.status_code == status.HTTP_200_OK
    assert r.json()["message"] == "エクスポートを受け付けました"
    assert r.json()["email"] == user_email

    # requests.postが呼ばれたことを確認
    mock_post.assert_called_once()
    call_args = mock_post.call_args
    assert len(sds_uuids) == len(call_args[1]["json"]["sds_uuid_list"])


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_export_company_sdses_with_english(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    """英語パラメータテスト: 英語(en)でエクスポートできることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    # テスト対象企業を作成
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社テスト",
        customer_id="test_customer",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)

    # テスト対象企業のユーザーを作成
    user_uuid = str(uuid.uuid4())
    user_email = random_email()
    test_user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="テスト",
        last_name="ユーザー",
        middle_name="",
        email=user_email,
        password="password123",
        company_id=company_uuid,
        role_id=RoleId.USER_EDITOR,
        phone="03-2222-2222",
        position="担当者",
        is_active=True,
    )
    crud.user.create(db, obj_in=test_user_in)

    # SDSを作成
    sds_uuid = str(uuid.uuid4())
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        name="Test SDS",
        replaced_name="Test SDS",
        timestamp=1234567890,
        created_by=user_uuid,
        updated_by=user_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        note="Test note",
        admin_note="Admin note",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="Test Product",
                sds_id=sds_uuid,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="None",
                    signal_word_id=SignalWordId.NONE.value,
                ),
                sds_section2_list=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[],
                ),
                sds_section1_importers=[],
                sds_section1_manufacturers=[],
                sds_section9_list=[],
            ),
        ],
        sds_section8=schemas.sds_section8.SdsSection8Create(
            id=0,
            sds_id=sds_uuid,
            skin_protection="Yes",
            protective_equipment_of_skin="REQUIRED",
        ),
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=sds_uuid,
            un_number="",
            un_number_list=[],
        ),
    )
    crud.sds.create(db, obj_in=sds_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=True,
    )

    # requestsモジュールのpostメソッドをモック
    mock_response = Mock()
    mock_response.raise_for_status = Mock()
    mock_post = mocker.patch("requests.post", return_value=mock_response)

    # 英語でエクスポートAPIを呼び出し
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "en",
            "user_email": user_email,
        },
    )

    assert r.status_code == status.HTTP_200_OK
    assert r.json()["message"] == "エクスポートを受け付けました"
    
    # requests.postが英語パラメータで呼ばれたことを確認
    mock_post.assert_called_once()
    call_args = mock_post.call_args
    assert call_args[1]["json"]["language"] == "en"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_export_company_sdses_company_not_found(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    """企業不存在テスト: 存在しない企業へのエクスポートリクエストで404が返ることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=True,
    )

    # 存在しない企業UUIDを使用
    nonexistent_company_uuid = str(uuid.uuid4())
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{nonexistent_company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "ja",
            "user_email": user_email,
        },
    )

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "企業が見つかりません"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_export_company_sdses_invalid_language(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    """無効な言語パラメータテスト: 無効な言語指定で400が返ることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    # テスト対象企業を作成
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社テスト",
        customer_id="test_customer",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=True,
    )

    # 無効な言語パラメータでエクスポートAPIを呼び出し
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "fr",  # フランス語（サポート外）
            "user_email": user_email,
        },
    )

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert r.json()["detail"] == "言語は 'ja' または 'en' を指定してください"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_export_company_sdses_no_sdses(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    """SDSが存在しないテスト: SDSが存在しない企業へのエクスポートで400が返ることを確認"""
    # 管理者企業を作成
    admin_company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=admin_company_in)

    # 管理者ユーザーを作成
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="管理者",
        last_name="テスト",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)

    # SDSを持たない企業を作成
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社テスト",
        customer_id="test_customer",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)

    db.commit()

    # Oktaモックの設定
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(sub=admin_email),
            None,
            None,
        ),
    )
    mocker.patch(
        "app.api.deps.is_group_user",
        return_value=True,
    )

    # SDSが存在しない企業にエクスポートAPIを呼び出し
    user_email = "test@example.com"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_uuid}/sdses/export",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "language": "ja",
            "user_email": user_email,
        },
    )

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert r.json()["detail"] == "この企業にはエクスポート可能なSDSがありません"


