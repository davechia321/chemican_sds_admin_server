from datetime import datetime
from sqlalchemy.orm import Session

from app import crud
from app.core import auth
from app.core.config import settings
from app.constant.enum import PlanId
from app.plugin.slack import sendError
from google.cloud import storage

from fastapi import BackgroundTasks


def get_plan_max_upload_amount(plan_id: int) -> str:
    return (
        PlanId(plan_id).to_max_upload()
        if PlanId(plan_id).to_max_upload() < PlanId.PAID_UNLIMITED
        else "上限なし"
    )


# 企業情報を別の企業にマージする
def merge_company(
    db: Session,
    migrate_sds: bool,
    migrate_user: bool,
    from_company_id: str,
    to_company_id: str,
    background_tasks: BackgroundTasks,
):
    # 企業に存在するSDSを取得し、移行＆削除
    if migrate_sds:
        storage_client = storage.Client()
        bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

        from_sdses = crud.sds.get_all_by_company_id(db, from_company_id)
        if len(from_sdses) > 0:
            for from_sds in from_sdses:
                # Google storageからSDSデータを移動
                # TODO: 遅すぎたら非同期にすること
                blobs = storage_client.list_blobs(
                    bucket, prefix=f"sds/{from_company_id}"
                )
                for blob in blobs:
                    file_name = blob.name.split("/")[-1]
                    destination_blob_name = str(f"sds/{to_company_id}/{file_name}")
                    try:
                        copied_blob = bucket.copy_blob(
                            blob, bucket, destination_blob_name
                        )
                        new_metadata={}
                        for key in copied_blob.metadata:
                            if key == "company_id":
                                new_metadata[key] = to_company_id
                            else:
                                new_metadata[key] = copied_blob.metadata[key]
                        copied_blob.metadata=new_metadata
                        copied_blob.patch()

                        bucket.delete_blob(blob.name)
                    except Exception as e:
                        error_message = (
                            f"SDSデータの移動中に予期せぬエラーが発生しました: {e}"
                            + f"\nFrom: {from_company_id}\nTo: {to_company_id}\nSDS UUID: {from_sds.uuid}"
                        )
                        print(error_message)
                        sendError(
                            url=settings.SLACK_WEBHOOK_URL_PLAN, text=error_message
                        )
                crud.sds.update_company_id(db, from_sds.uuid, to_company_id)

    # 企業に存在するユーザーを取得し、移行する
    if migrate_user:
        from_users = crud.user.get_all_by_company_id(db, from_company_id)
        for from_user in from_users:
            crud.user.update_company_id(db, from_user.uuid, to_company_id)

            # Update company ID within the Clerk user as background task
            background_tasks.add_task(
                auth.update_clerk_user_company_id,
                user_uuid=from_user.uuid,
                company_uuid=to_company_id,
            )


    # 移行済み企業を削除
    if migrate_sds or migrate_user:
        crud.sdsTag.delete_by_company_id(db, company_id=from_company_id)

        departments = crud.department.get_by_company_id(db, company_id=from_company_id)
        department_uuids = [v.uuid for v in departments]
        crud.sds_department.delete_by_department_uuids(db, department_uuids=department_uuids)
        crud.department_user.delete_by_department_uuids(db, department_uuids=department_uuids)

        deleted_at = datetime.now()
        crud.company.delete(db, uuid=from_company_id, deleted_at=deleted_at)
        crud.department.delete_company_departments(db, company_id=from_company_id)
