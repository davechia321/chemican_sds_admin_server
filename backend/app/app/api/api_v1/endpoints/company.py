from typing import Any
import uuid

from fastapi import APIRouter, Body, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate
from app.core.stripe import stripe_customer_create

router = APIRouter()


@router.get("/{company_id}", response_model=schemas.Company)
def get_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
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
                detail="The user with this username already exists in the system.",
            )

        company_id = str(uuid.uuid4())
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            customer_id=customer["id"],
            next_paid_at=None,
        )
        obj_in_user = UserCreate(
            name=name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            is_superuser=False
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