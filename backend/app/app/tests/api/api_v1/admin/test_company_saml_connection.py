from datetime import datetime, timezone, timedelta
from types import SimpleNamespace
import base64
import uuid

from app import crud, schemas
from app.constant.enum import CompanyFeatureId, PlanId, RoleId, OktaGroupId, AttachmentLimitId
from app.core.config import settings
from app.models.sds import Sds
from app.models.user import User
from app.tests.constant.seed import (customer_company_other_user_phone,
                                     customer_company_other_user_position)
from app.tests.utils.utils import random_email
from app.tests.utils.creator import create_company_feature_switch_schedule, create_company_v2

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.parametrize(
    ["company_id", "clerk_org_id", "domain_list", "saml_type", "active_features", "expected_status"],
    [
        (str(uuid.uuid4()), "org_1234567890", ["example.com"], "azure", [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION], status.HTTP_200_OK),
        # test missing parameters
        (str(uuid.uuid4()), "", ["example.com"], "azure", [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION], status.HTTP_422_UNPROCESSABLE_ENTITY),
        (str(uuid.uuid4()), "org_1234567890", [], "azure", [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION], status.HTTP_422_UNPROCESSABLE_ENTITY),
        (str(uuid.uuid4()), "org_1234567890", [], "", [CompanyFeatureId.MANAGE_SAML_AUTHENTICATION], status.HTTP_422_UNPROCESSABLE_ENTITY),
        # test without feature
        (str(uuid.uuid4()), "org_1234567890", ["example.com"], "azure", [], status.HTTP_400_BAD_REQUEST),
    ],
)
def test_create_company_saml_connection(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    create_company,
    company_id,
    clerk_org_id,
    domain_list,
    saml_type,
    active_features,
    expected_status,
    teardown,
    mocker,
):
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_admin_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            None,
            None,
        ),
    )

    company = create_company_v2(
        db=db,
        company_id=company_id,
        active_features=active_features,
    )

    data = {
        "clerk_org_id": clerk_org_id,
        "domain_list": domain_list,
        "saml_type": saml_type,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company_id}/saml/setting",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == expected_status
