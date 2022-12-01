import base64
from typing import Any, List

from fastapi import (
    APIRouter,
    Body,
    Depends,
    HTTPException,
    status,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[schemas.Company])
def get_companies(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        companies = crud.company.get_multi(
            db=db,
            skip=0,
            limit=1000,
        )

        # ASSISTANTは企業名が見えないようにする
        if current_user.role_id == RoleId.ASSISTANT:
            for i in range(len(companies)):
                companies[i].name = ""

        return JSONResponse(content=jsonable_encoder(companies))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bad Request",
        )


@router.get("/{company_id}/files/{uuid}", response_model=schemas.Company)
def get_admin_company_file_data(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        file = crud.file.get_file(
            db,
            uuid=uuid,
        )
        if file is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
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
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bad Request",
        )
