import base64
import copy
import datetime
import json
import time
import uuid
from typing import Any, Optional, List

from fastapi import (
    APIRouter,
    Body,
    Depends,
    File,
    Form,
    HTTPException,
    Path,
    Query,
    UploadFile,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.constant import DEFAULT_DATA
from app.constant.enum import PlanId, RoleId, StatusId
from app.core.config import settings
from app.crud.crud_stripe import (
    stripe_billing_portal_session_create,
    stripe_customer_create,
    stripe_payment_method_delete,
    stripe_payment_method_index,
    stripe_promotion_index,
    stripe_subscription_delete,
    stripe_subscription_schedule_create,
    stripe_subscription_schedule_show,
    stripe_subscription_schedule_update,
    stripe_subscription_show,
)
from app.libs.query import generateRegexQuery
from app.models.user import User
from app.plugin.aws import send_email
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.schemas.file import FileCreate, FileUpdate
from app.schemas.sds import SdsCreate, SdsUpdate
from app.schemas.user import UserCreate
from app.utils import generate_password_reset_token

router = APIRouter()


@router.get("/{company_id}", response_model=schemas.Company)
def get_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/{company_id}/portal", response_model=schemas.Company)
def get_company_customer_portal(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    url: str = Body(default="", embed=True),
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        session = stripe_billing_portal_session_create(
            customer_id=company.customer_id, return_url=url
        )

        res = jsonable_encoder(session)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/users", response_model=schemas.User)
def get_company_users(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        users = crud.company.get_company_users(db=db, company_id=company_id)

        res = jsonable_encoder(users)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/subscription", response_model=schemas.Company)
def get_company_subscription(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # サブスクリプションデータを取得
        subscription = stripe_subscription_show(
            subscription_id=company.subscription_id,
        )

        res = jsonable_encoder(subscription)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/", response_model=schemas.Company)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    name: str = Body(...),
    password: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone="",
            customer_id=customer["id"],
            subscription_id="",
            next_paid_at=None,
            company_id=PlanId.FREE,
            renewed_at=None,
            subscribed_at=None,
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            name=name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=RoleId.DEFAULT,
        )
        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/{company_id}/users", response_model=schemas.User)
def create_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    name: str = Body(""),
    email: EmailStr = Body(None),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )
        user_id = str(uuid.uuid4())
        user_in = UserCreate(
            uuid=user_id,
            name=name,
            email=email,
            company_id=company_id,
            password=str(uuid.uuid4()),
            is_active=True,
            role_id=RoleId.DEFAULT,
        )
        user = crud.user.create(db, obj_in=user_in)

        password_reset_token = generate_password_reset_token(email=email)

        send_email(
            toList=[email],
            subject=f"[ケミカンSDS-OCR]{current_user.name}様からケミカンSDS-OCRに招待されています",  # noqa
            content=f"""
お世話になります。
ケミカンSDS-OCRです。

ケミカンSDS-OCRは、SDSをアップロードするだけで、AI-OCRが自動でスキャンしデータ化するサービスです。

下記URLからパスワードを変更の上ご利用ください。
パスワード変更画面はこちらです。
{settings.API_SERVER_HOST}/#/reset-password?token={password_reset_token}

ぜひご利用ください。

===================================
株式会社Good Moneyger（グッドマネージャー）
〒104-0045
東京都中央区築地 3-7-1
===================================
            """,
        )

        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが追加されました\n企業名: {company.name}\nユーザー名: {name}\nEmail: {email}",
        )
        return user

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put(
    "/{company_id}",
    response_model=schemas.Company,
)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    name: str = Body(..., min_length=1),
    phone: str = Body(..., min_length=1),
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args:
        name(str): companyテーブルのname。
        phone(str): companyテーブルのphone。フォーマットは+81312345678

    Returns:
        schemas.Company : schemas.Company Object

    Note:
        企業の基本情報をアップデート
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        obj_in_company = CompanyUpdate(
            name=name,
            phone=phone,
            uuid=prev_company.uuid,
            customer_id=prev_company.customer_id,
            plan_id=prev_company.plan_id,
            subscription_id=prev_company.subscription_id,
            next_paid_at=prev_company.next_paid_at,
            subscribed_at=prev_company.subscribed_at,
            renewed_at=prev_company.renewed_at,
            deleted_at=prev_company.deleted_at,
        )

        # DBのアップデート
        next_company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )
        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.delete("/{company_id}/users/{email}", response_model=schemas.User)
def delete_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    email: str = "",
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        email(str): 削除するユーザーのemail
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        user = crud.user.delete(db, email=email)

        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"ユーザーが削除されました\n企業名: {company.name}\nユーザー名: {user.name}\nEmail: {user.email}",  # noqa
        )
        return user

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/{company_id}/subscription/schedule", response_model=schemas.Company)
def create_company_subscription_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    plan_id: int = Body(default=PlanId.FREE),
    customer_id: str = Body(default=""),
    description: str = Body(default=""),
    coupon_code: str = Body(default=""),
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        plan_id(str): 顧客が選択したプランのid, m_planのidに対応
        customer_id(str): stripeの顧客id。cus_xxxxxxxという表記
        description(str): サブスクリプションのメモデータ
        coupon_code(str): クーポンコード

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    Note:
        クーポンが存在しない場合はエラーは発生させずに、クーポン無しでサブスクリプションを開始する
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        if prev_company.plan_id != PlanId.FREE:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        prev_plan_id = prev_company.plan_id

        obj_in_subscription_schedule = dict(
            customer=customer_id,
            end_behavior="release",
            start_date=int(time.time()),
            phases=[
                {
                    "items": [
                        {
                            "price": PlanId(plan_id).to_price_id(),
                            "quantity": 1,
                        },
                    ],
                    "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,
                },
            ],
            metadata={
                "company_id": company_id,
            },
            default_settings={
                "description": description,
            },
        )

        # クーポンのID(promo_xxxxxx)を取得
        if coupon_code != "":
            promotions = stripe_promotion_index(coupon_code=coupon_code)
            if len(promotions["data"]) > 0:  # type: ignore
                obj_in_subscription_schedule["phases"][0][  # type: ignore
                    "coupon"
                ] = promotions["data"][0]["coupon"][
                    "id"
                ]  # type: ignore

        # サブスクリプションのスケジュールを作成
        schedule = stripe_subscription_schedule_create(
            obj_in_subscription_schedule,
        )

        # 作成したサブスクリプションのデータを取得し、current_period_end(次の支払日)を取得する
        subscription = stripe_subscription_show(
            subscription_id=schedule["subscription"]
        )

        # companyテーブルのplan_idのみをアップデート
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            subscription_id=schedule["subscription"],
            plan_id=plan_id,
            next_paid_at=datetime.datetime.fromtimestamp(
                subscription["current_period_end"]
            ),
            renewed_at=datetime.datetime.fromtimestamp(
                schedule["current_phase"]["end_date"]
            ),
            subscribed_at=datetime.datetime.fromtimestamp(
                schedule["current_phase"]["start_date"]
            ),
        )

        # DBのアップデート
        next_company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text=f"契約プランが変更されました\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
        )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put(
    "/{company_id}/subscription/schedule",
    response_model=schemas.Company,
)
def update_company_subscription_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    plan_id: int = Body(default=PlanId.FREE, embed=True),
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object

    Note:
        アップグレードは今のプランをアップグレードし、ダウングレードは次回更新以降の契約をダウングレードする。
        そのため、ダウングレードはscheduleを追加する処理になる
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 購読してなければエラー
        if prev_company.subscription_id == "":
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 同じプランでリクエストをしようとするとエラーにする
        if prev_company.plan_id == plan_id:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        prev_plan_id = prev_company.plan_id

        # 更新前のサブスクリプションデータを取得
        prev_subscription = stripe_subscription_show(
            subscription_id=prev_company.subscription_id,
        )

        # 更新前のスケジュールデータを取得
        prev_subscription_schedule = stripe_subscription_schedule_show(
            subscription_schedule_id=prev_subscription["schedule"],
        )

        if PlanId(plan_id) > PlanId(prev_company.plan_id):
            # アップグレード
            stripe_subscription_schedule_update(
                subscription_schedule_id=prev_subscription_schedule["id"],
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        {
                            "items": [
                                {
                                    "price": PlanId(plan_id).to_price_id(),
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_subscription_schedule["phases"][0][
                                "start_date"
                            ],
                            "end_date": prev_subscription_schedule["phases"][0][
                                "end_date"
                            ],
                        },
                    ],
                ),
            )

            # companyテーブルのplan_idのみをアップデート
            obj_in_company = CompanyUpdate(
                uuid=prev_company.uuid,
                name=prev_company.name,
                phone=prev_company.phone,
                customer_id=prev_company.customer_id,
                plan_id=plan_id,
                next_paid_at=prev_company.next_paid_at,
                subscribed_at=datetime.datetime.fromtimestamp(
                    prev_subscription_schedule["phases"][0]["start_date"]
                ),
                renewed_at=datetime.datetime.fromtimestamp(
                    prev_subscription_schedule["phases"][0]["end_date"],
                ),
                subscription_id=prev_company.subscription_id,
            )

            # DBのアップデート
            next_company = crud.company.update(
                db,
                db_obj=prev_company,
                obj_in=obj_in_company,
            )

            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"契約プランが変更されました\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
            )
        else:
            # ダウングレード
            stripe_subscription_schedule_update(
                subscription_schedule_id=prev_subscription_schedule["id"],
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        # 現在のphase(更新)
                        prev_subscription_schedule["phases"][0],
                        # 次のphase(更新)
                        {
                            "items": [
                                {
                                    "price": PlanId(plan_id).to_price_id(),
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_subscription_schedule["phases"][0][
                                "end_date"
                            ],
                            "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,  # noqa
                        },
                    ],
                ),
            )
            # DBはアップデートしないが、返却する値を一定にするために、fetchする
            next_company = crud.company.get_by_uuid(
                db=db,
                uuid=company_id,
            )

            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"契約プランが変更されました(ダウングレード)\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
            )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.delete(
    "/{company_id}",
    response_model=schemas.Stripe,
)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。

    Returns: None

    Note:
        フリープランのみ削除を受け付ける
        stripe上の顧客データ(cus_xxxxxxx)は残しておくが、クレジットカード情報は削除する
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 有料アカウントならエラー
        if prev_company.plan_id >= PlanId.STARTER:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        if prev_company.subscription_id != "":
            stripe_subscription_delete(
                subscription_id=prev_company.subscription_id,
            )

        payments = stripe_payment_method_index(customer_id=prev_company.customer_id)

        for payment in payments["data"]:
            payment_id = payment["id"]

            stripe_payment_method_delete(payment_method_id=payment_id)

        # companyテーブルのplan_idをFREEにして、deleted_atにフラグを立てる
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            plan_id=PlanId.FREE,
            next_paid_at=None,
            subscribed_at=None,
            renewed_at=None,
            subscription_id="",
            deleted_at=datetime.datetime.now(),
        )

        # DBのアップデート: 企業に属するuserにdeleted_atのフラグをつけてから, companyのdelted_atを更新する
        crud.user.delete_company_users(
            db,
            company_id=prev_company.uuid,
        )
        next_company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/{company_id}/analisys", response_model=schemas.Company)
async def post_sds_files(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_list: list[UploadFile] = File(...),
    note: str = Form(default=""),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ

    Returns: None

    Note:
        スキャンする前に、現在アップロードしているSDSの枚数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
        Cloud Functionsでスキャン処理をする
    """
    try:
        # ファイルの数をカウントする
        count_files = crud.file.count_company_files(db=db, company_id=company_id)
        # プランごとに設定されたファイル数を超えていたらエラー
        if count_files + len(sds_list) > PlanId(company.plan_id).to_max_upload():
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        obj_in_list: list[FileCreate] = []
        for file in sds_list:
            filename = file.filename

            # アップロードするデータを初期化
            file_uuid: str = str(uuid.uuid4())
            sds_uuid: str = str(uuid.uuid4())
            timestamp: int = int(datetime.datetime.now().timestamp())
            upload_filename = f"{timestamp}.{filename}"  # 例: 1665318031.filename.pdf
            file_path = f"sds/{company_id}/{upload_filename}"

            # DBに保存
            obj_in = FileCreate(
                uuid=file_uuid,
                name=filename,
                timestamp=timestamp,
                company_id=company_id,
                user_id=current_user.uuid,
                published_at=None,
                revised_at=None,
                status_id=StatusId.PROCESSING,
                note=note,
                sds=SdsCreate(
                    uuid=sds_uuid,
                    company_id=company_id,
                    file_id=file_uuid,
                    data=json.dumps(copy.deepcopy(DEFAULT_DATA)),
                    deleted_at=None,
                    whole_text="",
                    product_name="",
                ),
            )
            obj_in_list.append(obj_in)
        crud.file.create_bulk(db=db, list_obj_in=obj_in_list)

        for i, file in enumerate(sds_list):
            filename = obj_in_list[i].name
            pdf_bytes = file.file.read()
            file_uuid: str = obj_in_list[i].uuid
            sds_uuid: str = obj_in_list[i].sds.uuid
            timestamp: int = obj_in_list[i].timestamp
            upload_filename = f"{timestamp}.{filename}"  # 例: 1665318031.filename.pdf
            file_path = f"sds/{company_id}/{upload_filename}"

            # ファイルをstorageにアップロード
            crud.crud_storage.upload(
                bucket=settings.GOOGLE_STORAGE_BUCKET,
                filebytes=pdf_bytes,
                path=file_path,
                metadata={
                    "file_uuid": file_uuid,
                    "sds_uuid": sds_uuid,
                    "filename": filename,
                    "upload_filename": upload_filename,
                    "timestamp": timestamp,
                    "company_id": company_id,
                },
                content_type=file.content_type,
            )

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put("/{company_id}/files/delete", response_model=schemas.File)
def delete_company_files(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    file_uuid_list: list[str] = Form(...),
    company=Depends(deps.is_company_user),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        file_uuid_list(list[str]): 削除するfileデータのuuidのリスト
    Returns:
        None
    """
    try:
        files = crud.file.updateDeletedAtBulk(
            db=db,
            uuid_list=file_uuid_list,
            company_id=company_id,
            deleted_at=datetime.datetime.now(),
        )
        res = jsonable_encoder(files)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put("/{company_id}/files/{file_id}", response_model=schemas.Company)
async def update_sds_files(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    file_id: str = "",
    note: str = Body(default=""),
    status_id: str = Body(default=""),
    company_name: str = Body(default=""),
    product_name: str = Body(default=""),
    data: str = Body(default=""),
    published_at: str = Body(default=None),
    revised_at: datetime.date = Body(default=None),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ

    Returns: None

    Note:
        スキャンする前に、現在アップロードしているSDSの枚数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
        Cloud Functionsでスキャン処理をする
    """
    try:
        prev_file = crud.file.get_file(db=db, uuid=file_id)
        if prev_file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # DBに保存
        obj_in = FileUpdate(
            uuid=prev_file.uuid,
            name=prev_file.name,
            timestamp=prev_file.timestamp,
            company_id=prev_file.company_id,
            user_id=prev_file.user_id,
            published_at=published_at,
            revised_at=revised_at,
            status_id=status_id,
            note=note,
            sds=SdsUpdate(
                uuid=prev_file.sds.uuid,
                company_id=prev_file.sds.company_id,
                file_id=prev_file.sds.file_id,
                data=data,
                deleted_at=None,
                whole_text=prev_file.sds.whole_text,
                company_name=company_name,
                product_name=product_name,
            ),
        )

        crud.file.update(db=db, db_obj=prev_file, obj_in=obj_in)

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/file/{uuid}", response_model=schemas.Company)
def get_company_file_data(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    uuid: str = "",
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        file = crud.file.get_file(
            db,
            uuid=uuid,
        )
        if file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        filepath = f"sds/{company_id}/{file.timestamp}.{file.name}"
        filename = f"{file.timestamp}.{file.name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(filepath=filepath, filename=filename)

        res = jsonable_encoder(
            {
                "data": base64.b64encode(content),
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/files", response_model=schemas.Company)
def get_company_files(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword: Optional[list[str]] = Query(default=None),
    status_id_list: Optional[List[int]] = Query(None),
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        if status_id_list is None:
            status_id_list = [
                StatusId.PROCESSING,
                StatusId.ANALIZED,
                StatusId.ASSISTANT_CHECKING,
                StatusId.ASSISTANT_DONE,
                StatusId.PROCESSED,
                StatusId.COMPLETED,
                StatusId.ERROR,
            ]

        if keyword is not None and len(keyword) > 0:
            regexQuery = generateRegexQuery(keyword)
        else:
            regexQuery = "(.*.*)"

        files = crud.file.get_company_files(
            db,
            company_id=company_id,
            query=regexQuery,
            status_id_list=status_id_list,
        )
        for i in range(len(files)):
            files[i].assistant_logs = []

        res = jsonable_encoder(
            {
                "files": files,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/files/count", response_model=schemas.Company)
def get_company_files_count(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword: Optional[list[str]] = Query(default=None),
    status_id_list: Optional[List[int]] = Query(None),
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        if status_id_list is None:
            status_id_list = [
                StatusId.PROCESSING,
                StatusId.ANALIZED,
                StatusId.ASSISTANT_CHECKING,
                StatusId.ASSISTANT_DONE,
                StatusId.PROCESSED,
                StatusId.COMPLETED,
                StatusId.ERROR,
            ]

        if keyword is not None and len(keyword) > 0:
            regexQuery = generateRegexQuery(keyword)
        else:
            regexQuery = "(.*.*)"

        count = crud.file.count_company_files(
            db,
            company_id=company_id,
            query=regexQuery,
            status_id_list=status_id_list,
        )

        res = jsonable_encoder(
            {
                "total": count,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
