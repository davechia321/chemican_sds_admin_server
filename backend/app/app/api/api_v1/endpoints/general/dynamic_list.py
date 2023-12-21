import os
from datetime import datetime, timedelta
from typing import Any, Optional

from app import crud
from app.api import deps
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import api_search_contact_by_email
from app.plugin.slack import sendSlackNotification

from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from app.schemas.base import BaseSchema
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class ReadDynamicListsItem(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_by: str
    total: int
    updated_at: Optional[datetime] = None
    last_count: int = 0


class ReadDynamicLists(BaseSchema):
    total: int
    items: list[ReadDynamicListsItem]


class ReadDynamicList(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_by: str
    total: int
    updated_at: Optional[datetime] = None
    last_count: int = 0


class RequestDynamicList(BaseSchema):
    message: str


@router.get("", response_model=ReadDynamicLists)
def read_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = 50,
    page: Optional[int] = 0,
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        skip = page * limit

        dynamic_lists = crud.dynamic_list.get_multi_by_company_id(
            db=db, company_id=current_user.company_id, limit=limit, skip=skip
        )

        for dl in dynamic_lists:
            dl.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(
                db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)
            last_updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
                db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)

            # updated_at を設定
            if last_updated_at:
                dl.updated_at = last_updated_at

        total = crud.dynamic_list.count(
            db=db, company_id=current_user.company_id)

        def custom_sort(dl):
            two_weeks_ago = datetime.now() - timedelta(weeks=2)

            if dl.updated_at:
                is_new = dl.total != 0 and dl.updated_at > two_weeks_ago
            else:
                is_new = False

            new_sort = 1 if is_new else 2

            return (new_sort, -dl.updated_at.timestamp() or datetime.min.timestamp(), -dl.created_at.timestamp(), -dl.total)

        dynamic_lists.sort(key=custom_sort)
        res = jsonable_encoder({
            "total": total,
            "items": dynamic_lists,
        })
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{dynamic_list_id}", response_model=ReadDynamicList)
def read_dynamic_list(
    *,
    db: Session = Depends(deps.get_db),
    dynamic_list_id: int,
    current_user: User = Depends(deps.is_whitelist_ip_return_user)
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if current_user.company_id != dynamic_list.company_id:
            raise ValueError("指定されたIDのDynamicListの閲覧権限がありません。")

        if not dynamic_list:
            raise ValueError("指定されたIDのDynamicListは存在しません。")
        dynamic_list.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(
            db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id)
        dynamic_list.updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
            db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id) or None

        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/request", response_model=RequestDynamicList, status_code=201)
def request_dynamic_list(
    company_name: str = Body(...),
    description: str = Body(...),
    current_user: User = Depends(deps.is_whitelist_ip_return_user)
) -> Any:
    """

    """

    try:
        contact = api_search_contact_by_email(current_user.email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            hubspot_url = "Error：詳細を確認してください"

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_DYNAMIC_LIST,
            text=f"動的リスト作成の問い合わせがありました\n企業名: {company_name}\n氏名: {current_user.last_name + current_user.first_name}\nEmail: {current_user.email}\n部署名: {current_user.department}\n役職: {current_user.position}\n電話番号: {current_user.phone}\nHubspot URL: {hubspot_url}\n詳細: {description}",  # noqa
        )

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
