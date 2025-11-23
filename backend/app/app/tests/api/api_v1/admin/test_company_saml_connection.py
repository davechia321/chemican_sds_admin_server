import uuid
from types import SimpleNamespace

import pytest
from fastapi import status
from fastapi.testclient import TestClient

from app.constant.enum import CompanyFeatureId
from app.core.config import settings
from app.tests.utils.creator import create_company_v2


@pytest.mark.parametrize(
    "clerk_org_id,domains,saml_type,active_features,expected_status",
    [
        # 有効な単一ドメイン（Azure）
        (
            "org_123456789001",
            ["example.com"],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_200_OK,
        ),
        # 有効な複数ドメイン
        (
            "org_123456789002",
            ["example.com", "test.com"],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_200_OK,
        ),
        # 有効な異なるSAMLタイプ
        (
            "org_123456789003",
            ["example.com"],
            "okta",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_200_OK,
        ),
        # 無効なSAMLタイプ
        (
            "org_123456789004",
            ["example.com"],
            "invalid_type",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 重複したドメイン
        (
            "org_123456789005",
            ["example.com", "example.com"],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 無効なドメイン形式
        (
            "org_123456789006",
            ["not_a_domain"],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 必須項目がすべて不足
        ("", [], "", [], status.HTTP_400_BAD_REQUEST),
        # ドメインリストが空
        (
            "org_123456789007",
            [],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 空文字列のドメイン
        (
            "org_123456789008",
            [""],
            "azure",
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 非アクティブな会社（機能なし）
        ("org_123456789009", ["example.com"], "azure", [], status.HTTP_400_BAD_REQUEST),
    ],
)
def test_create_company_saml_setting(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    clerk_org_id,
    domains,
    saml_type,
    active_features,
    expected_status,
    teardown,
):
    # 認証とグループ所属のモック
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    company_id = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id,
        active_features=active_features,
    )

    payload = {
        "clerk_org_id": clerk_org_id,
        "domains": domains,
        "saml_type": saml_type,
    }
    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response.status_code == expected_status


@pytest.mark.parametrize(
    "active_features,expected_status",
    [
        ([CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value], status.HTTP_200_OK),
        ([], status.HTTP_404_NOT_FOUND),
    ],
)
def test_delete_company_saml_setting(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    active_features,
    expected_status,
    teardown,
):
    # 認証とグループ所属のモック
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    company_id = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id,
        active_features=active_features,
    )

    # 初期SAML設定を作成
    payload = {
        "clerk_org_id": "org_1234567890",
        "domains": ["example.com"],
        "saml_type": "azure",
    }
    client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    # Delete SAML setting
    response = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response.status_code == expected_status


@pytest.mark.parametrize(
    "initial_payload,update_payload,active_features,expected_status",
    [
        # 有効な更新: ドメインの変更
        (
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com", "test.com"],
                "saml_type": "azure",
            },
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_200_OK,
        ),
        # 無効な更新: 無効な saml_type を設定しました
        (
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "invalid_type",
            },
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 無効な更新: 重複したドメイン
        (
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com", "example.com"],
                "saml_type": "azure",
            },
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 無効な更新: ドメインが空です
        (
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            {"clerk_org_id": "org_1234567890", "domains": [], "saml_type": "azure"},
            [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ),
        # 無効な更新: 非アクティブな会社
        (
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            {
                "clerk_org_id": "org_1234567890",
                "domains": ["example.com"],
                "saml_type": "azure",
            },
            [],
            status.HTTP_404_NOT_FOUND,
        ),
    ],
)
def test_update_company_saml_setting(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    initial_payload,
    update_payload,
    active_features,
    expected_status,
    teardown,
):
    # 認証とグループ所属のモック
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    company_id = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id,
        active_features=active_features,
    )

    # 初期SAML設定を作成
    initial_payload_with_id = dict(initial_payload)
    initial_payload_with_id["company_id"] = company_id
    client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=initial_payload_with_id,  # <-- company_id を含むペイロードを使用する
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    # SAML設定を更新
    update_payload_with_id = dict(update_payload)
    update_payload_with_id["company_id"] = company_id
    response = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=update_payload_with_id,  # <-- company_id を含むペイロードを使用する
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response.status_code == expected_status


def test_create_company_saml_setting_disables_mfa(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    teardown,
):
    """Test that creating SAML setting disables MFA for all company users"""
    # Mock authentication and groups
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    # Mock the MFA disable function to return success
    mock_disable_mfa = mocker.patch("app.core.auth.disable_mfa_for_company_users", 
                                   return_value=True)
    
    # Mock getting company users
    from app.models import User
    mock_user_1 = User(uuid="user1", email="user1@example.com")
    mock_user_2 = User(uuid="user2", email="user2@example.com") 
    mocker.patch("app.crud.user.get_all_by_company_id", return_value=[mock_user_1, mock_user_2])

    company_id = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload = {
        "clerk_org_id": "org_123456789001",
        "domains": ["example.com"],
        "saml_type": "azure",
    }

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert response.status_code == status.HTTP_200_OK
    # Verify that MFA disable was called with the correct user UUIDs
    mock_disable_mfa.assert_called_once_with(["user1", "user2"])


def test_update_company_saml_setting_disables_mfa(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    teardown,
):
    """Test that updating SAML setting disables MFA for all company users"""
    # Mock authentication and groups
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    # Mock the MFA disable function to return success
    mock_disable_mfa = mocker.patch("app.core.auth.disable_mfa_for_company_users",
                                   return_value=True)

    # Mock getting company users
    from app.models import User
    mock_user_1 = User(uuid="user1", email="user1@example.com")
    mock_user_2 = User(uuid="user2", email="user2@example.com")
    mocker.patch("app.crud.user.get_all_by_company_id", return_value=[mock_user_1, mock_user_2])

    company_id = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    # First create a SAML setting
    initial_payload = {
        "clerk_org_id": "org_123456789001",
        "domains": ["example.com"],
        "saml_type": "azure",
        "company_id": company_id,
    }
    client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=initial_payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    # Reset the mock call count
    mock_disable_mfa.reset_mock()

    # Now update the SAML setting
    update_payload = {
        "clerk_org_id": "org_987654321001",
        "domains": ["newdomain.com"],
        "saml_type": "okta",
        "company_id": company_id,
    }

    response = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id}/saml/setting",
        json=update_payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert response.status_code == status.HTTP_200_OK
    # Verify that MFA disable was called with the correct user UUIDs
    mock_disable_mfa.assert_called_once_with(["user1", "user2"])


def test_create_company_saml_setting_with_domain_conflict_jit_on(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    teardown,
):
    """Test that creating SAML setting fails when domain is already used and JIT is enabled"""
    # Mock authentication and groups
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    # Create first company with SAML setting (JIT enabled)
    company_id_1 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_1,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_1 = {
        "clerk_org_id": "org_company1",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": True,
    }
    response_1 = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id_1}/saml/setting",
        json=payload_1,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response_1.status_code == status.HTTP_200_OK

    # Try to create second company with same domain (JIT disabled) - should fail
    company_id_2 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_2,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_2 = {
        "clerk_org_id": "org_company2",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": False,
    }
    response_2 = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id_2}/saml/setting",
        json=payload_2,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response_2.status_code == status.HTTP_409_CONFLICT
    assert "example.com" in response_2.json()["conflicting_domains"]


def test_create_company_saml_setting_with_domain_no_conflict_both_jit_off(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    teardown,
):
    """Test that creating SAML setting succeeds when domain is used but both have JIT disabled"""
    # Mock authentication and groups
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    # Create first company with SAML setting (JIT disabled)
    company_id_1 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_1,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_1 = {
        "clerk_org_id": "org_company1",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": False,
    }
    response_1 = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id_1}/saml/setting",
        json=payload_1,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response_1.status_code == status.HTTP_200_OK

    # Create second company with same domain (JIT disabled) - should succeed
    company_id_2 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_2,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_2 = {
        "clerk_org_id": "org_company2",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": False,
    }
    response_2 = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/{company_id_2}/saml/setting",
        json=payload_2,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response_2.status_code == status.HTTP_200_OK


def test_update_company_saml_setting_with_domain_conflict(
    client: TestClient,
    db,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    mocker,
    teardown,
):
    """Test updating SAML setting fails when domain conflict with JIT enabled"""
    # Mock authentication and groups
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(None, dict(sub=create_admin_user.email), None, None),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                SimpleNamespace(
                    **dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN
            ],
            None,
            None,
        ),
    )

    # Create first company with SAML setting (JIT enabled)
    company_id_1 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_1,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_1 = {
        "clerk_org_id": "org_company1",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": True,
    }
    client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/"
        f"{company_id_1}/saml/setting",
        json=payload_1,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    # Create second company with different domain (JIT disabled)
    company_id_2 = str(uuid.uuid4())
    create_company_v2(
        db=db,
        company_id=company_id_2,
        active_features=[CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value],
    )

    payload_2 = {
        "clerk_org_id": "org_company2",
        "domains": ["test.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": False,
    }
    client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/"
        f"{company_id_2}/saml/setting",
        json=payload_2,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    # Update second company with first company's domain - should fail
    update_payload = {
        "clerk_org_id": "org_company2",
        "domains": ["example.com"],
        "saml_type": "azure",
        "auto_provisioning_enabled": False,
        "company_id": company_id_2,
    }
    response = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/company_features/"
        f"{company_id_2}/saml/setting",
        json=update_payload,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert response.status_code == status.HTTP_409_CONFLICT
    assert "example.com" in response.json()["conflicting_domains"]
