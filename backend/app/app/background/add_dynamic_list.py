from app import crud
from app.db.session import SessionLocal
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import DynamicListCreate
from fastapi import BackgroundTasks, FastAPI
from fastapi.responses import JSONResponse

cloud_logger = CloudLogger()

def task_add_dynamic_list(company_id: str):
    db = SessionLocal()

    try:
        obj_in_ishl = DynamicListCreate(
            company_id=company_id,
            name="安衛法のリスクアセスメント対象物質を含む可能性のあるSDS一覧",
            description="-",
            created_by="ケミカン運営",
            query=f"SELECT * FROM sds WHERE company_id = '{company_id}'",
        )

        obj_in_svhc = DynamicListCreate(
            company_id=company_id,
            name="REACH規則 第29次 SVHC物質を含む可能性のあるSDS一覧",
            description="-",
            created_by="ケミカン運営",
            query=f"SELECT * FROM sds WHERE company_id = '{company_id}'",
        )

        obj_in_5years = DynamicListCreate(
            company_id=company_id,
            name="更新日から5年以上が経過しているSDS一覧",
            description="-",
            created_by="ケミカン運営",
            query=f"SELECT * FROM sds WHERE company_id = '{company_id}'",
        )

        dynamic_list_ishl = crud.dynamic_list.create(db=db, obj_in=obj_in_ishl)
        dynamic_list_svhc = crud.dynamic_list.create(db=db, obj_in=obj_in_svhc)
        dynamic_list_5years = crud.dynamic_list.create(db=db, obj_in=obj_in_5years)

        db.commit()

        return None

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)