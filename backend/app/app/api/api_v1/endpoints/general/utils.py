from typing import Any

from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from app import schemas
from app.api import deps

router = APIRouter()


@router.get("/get-client-ip", response_model=schemas.IpAddress, status_code=200)
def get_client_ip(
    *,
    client_ip: str = Depends(deps.get_client_ip),
) -> Any:
    """
    Get client IP.
    """
    res = jsonable_encoder({"ip_address": client_ip})
    return JSONResponse(content=res)
