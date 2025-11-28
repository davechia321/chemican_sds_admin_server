from datetime import datetime, timedelta
from typing import Any, Generator, Optional

from app import crud, models
from app.constant.constant import LIMITED_LOGIN_WEEKS
from app.core.config import settings
from app.plugin.okta import is_group_user
from app.db.session import SessionLocal
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from okta_jwt_verifier import AccessTokenVerifier, BaseJWTVerifier, exceptions
from pydantic import ValidationError
from pydantic.networks import IPv4Address, IPv6Address
from sqlalchemy.orm import Session

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token"
)


def get_db() -> Generator:
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


async def get_okta_token(request: Request) -> Optional[str]:
    try:
        okta_token = request.headers.get("Authorization", None)
        parts = okta_token.split()
        if parts[0].lower() != 'bearer':
            raise HTTPException(status_code=403, detail="Invalid Token Header")
        elif len(parts) == 1:
            raise HTTPException(status_code=403, detail="Invalid Token Header")
        elif len(parts) > 2:
            raise HTTPException(status_code=403, detail="Invalid Token Header")

        return parts[1]
    except Exception:
        return None


async def verify_okta_token(
    token: Optional[str] = Depends(get_okta_token),
) -> Optional[Any]:
    if token:
        try:
            jwt_verifier = AccessTokenVerifier(
                issuer=settings.OKTA_ISSUER,
                audience=settings.OKTA_AUDIENCE,
            )
            await jwt_verifier.verify(token)

            jwt_verifier = BaseJWTVerifier(
                issuer=settings.OKTA_ISSUER,
                client_id=settings.OKTA_CLIENT_ID,
                audience=settings.OKTA_AUDIENCE,
            )
            _, claims, _, _ = jwt_verifier.parse_token(token)
            if claims.get("cid", "") != settings.OKTA_CLIENT_ID:
                raise HTTPException(
                    status_code=403, detail="Invalid Token Header")

            return jwt_verifier.parse_token(token)
        except exceptions.JWTValidationException:
            raise HTTPException(status_code=401, detail="Token has expired")
        except exceptions.JWTInvalidConfigException:
            raise HTTPException(
                status_code=401, detail="Configuration is invalid")
        except exceptions.JWKException:
            raise HTTPException(
                status_code=401, detail="JWK Error")
        except Exception:
            raise HTTPException(
                status_code=400, detail="Bad Request")
    else:
        raise HTTPException(status_code=403, detail="Invalid Token Header")


async def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(reusable_oauth2),
    okta_token: Optional[str] = Depends(get_okta_token),
) -> models.User:
    try:
        _, claims, _, _ = await verify_okta_token(okta_token)
    except jwt.ExpiredSignatureError as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ログインの有効期限が切れました。再度ログインをしてください",
        )
    except (jwt.JWTError, ValidationError) as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="無効なトークンです。再度ログインをしてください",
        )
    user = crud.admin_user.get_by_email(db, email=claims.get("sub", ""))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


async def get_okta_user(
    okta_token: Optional[str] = Depends(get_okta_token),
):
    try:
        _, claims, _, _ = await verify_okta_token(okta_token)
    except jwt.ExpiredSignatureError as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ログインの有効期限が切れました。再度ログインをしてください",
        )
    except (jwt.JWTError, ValidationError) as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="無効なトークンです。再度ログインをしてください",
        )
    return claims


def get_current_active_user(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not current_user.is_active and (datetime.now() - current_user.created_at > timedelta(weeks=LIMITED_LOGIN_WEEKS)):
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def is_assistant_and_more(
    db: Session = Depends(get_db),
    okta_token: Optional[str] = Depends(get_okta_token),
) -> models.User:
    _, claims, _, _ = await verify_okta_token(okta_token)

    _is_group_user = await is_group_user(
        group_id_list=[
            *settings.OKTA_GROUP_ID_ASSISTANT,
            *settings.OKTA_GROUP_ID_SUPERVISOR,
            *settings.OKTA_GROUP_ID_MANAGER,
            *settings.OKTA_GROUP_ID_ADMIN,
        ],
        user_id=claims.get("uid", "")
    )
    if _is_group_user is False:
        raise HTTPException(status_code=403, detail="Not Authorized Role")

    user = crud.admin_user.get_by_email(db, email=claims.get("sub", ""))
    return user


async def is_supervisor_and_more(
    db: Session = Depends(get_db),
    okta_token: Optional[str] = Depends(get_okta_token),
) -> models.User:
    _, claims, _, _ = await verify_okta_token(okta_token)

    _is_group_user = await is_group_user(
        group_id_list=[
            *settings.OKTA_GROUP_ID_SUPERVISOR,
            *settings.OKTA_GROUP_ID_MANAGER,
            *settings.OKTA_GROUP_ID_ADMIN,
        ],
        user_id=claims.get("uid", "")
    )
    if _is_group_user is False:
        raise HTTPException(status_code=403, detail="Not Authorized Role")

    user = crud.admin_user.get_by_email(db, email=claims.get("sub", ""))
    return user


async def is_manager_and_more(
    db: Session = Depends(get_db),
    okta_token: Optional[str] = Depends(get_okta_token),
) -> models.User:
    _, claims, _, _ = await verify_okta_token(okta_token)

    _is_group_user = await is_group_user(
        group_id_list=[
            *settings.OKTA_GROUP_ID_MANAGER,
            *settings.OKTA_GROUP_ID_ADMIN,
        ],
        user_id=claims.get("uid", "")
    )
    if _is_group_user is False:
        raise HTTPException(status_code=403, detail="Not Authorized Role")

    user = crud.admin_user.get_by_email(db, email=claims.get("sub", ""))
    # if user is None:
    #     raise HTTPException(status_code=404, detail="User not found")
    return user


async def is_admin(
    db: Session = Depends(get_db),
    okta_token: Optional[str] = Depends(get_okta_token),
) -> models.User:
    _, claims, _, _ = await verify_okta_token(okta_token)

    _is_group_user = await is_group_user(
        group_id_list=[*settings.OKTA_GROUP_ID_ADMIN],
        user_id=claims.get("uid", "")
    )
    if _is_group_user is False:
        raise HTTPException(status_code=403, detail="Not Authorized Role")

    user = crud.admin_user.get_by_email(db, email=claims.get("sub", ""))
    # if user is None:
    #     raise HTTPException(status_code=404, detail="User not found")
    return user


def is_company_user(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    company_id: str = "",
) -> models.Company:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )

    if company.uuid != company_id:
        raise HTTPException(status_code=403, detail="Not Company User")
    return company


def is_auth(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    user_id: str = "",
) -> models.User:
    user = crud.admin_user.get_by_uuid(
        db=db,
        uuid=user_id,
    )
    if user is None:
        raise HTTPException(status_code=403, detail="Not User")

    if user.uuid != current_user.uuid:
        raise HTTPException(status_code=403, detail="Not User")
    return user


async def get_client_ip(request: Request) -> str:
    """
    Helper function to get the client's IP address
    """
    try:
        # Fastlyがリクエストを受信した場合は、fastly-client-ipヘッダーからIPアドレスを取得する
        client_ip = request.headers.get("fastly-client-ip")
        if not client_ip:
            # プロキシ経由の場合は、X-Forwarded-ForヘッダーからIPアドレスを取得する
            if request.headers.get("X-Forwarded-For"):
                client_ip = (
                    request.headers.get(
                        "X-Forwarded-For").split(",")[0].strip()
                )
            # プロキシ経由でない場合は、リクエストからIPアドレスを取得する
            else:
                client_ip = request.client.host
        # IPアドレスの形式であるかをチェックする
        try:
            # IPv4アドレスの形式であるかをチェックする
            return IPv4Address(client_ip).exploded
        except (ValidationError, ValueError):
            # IPv6アドレスの形式であるかをチェックする
            return IPv6Address(client_ip).exploded
    except Exception:
        return ""


def is_whitelist_ip(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    client_ip: str = Depends(get_client_ip),
) -> Optional[str]:
    """ """
    """
    FastAPI dependency that checks the client's IP address against a whitelist of allowed IP addresses
    """
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db, company_id=current_user.company_id
    )
    # ホワイトリスト登録されたIPアドレスがない場合は、全てのIPアドレスを許可する
    # ホワイトリスト登録されたIPアドレスがある場合は、ホワイトリストに登録されたIPアドレスのみ許可する
    if len(whitelist_ips) == 0 or any(
        [client_ip == whitelist_ip.ip_address for whitelist_ip in whitelist_ips]
    ):
        return client_ip
    else:
        raise HTTPException(
            status_code=403, detail="Not Allowed IP: " + client_ip)


def is_whitelist_ip_return_user(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    client_ip: str = Depends(get_client_ip),
) -> Optional[models.User]:
    """ """
    """
    FastAPI dependency that checks the client's IP address against a whitelist of allowed IP addresses
    """
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db, company_id=current_user.company_id
    )
    # ホワイトリスト登録されたIPアドレスがない場合は、全てのIPアドレスを許可する
    # ホワイトリスト登録されたIPアドレスがある場合は、ホワイトリストに登録されたIPアドレスのみ許可する
    if len(whitelist_ips) == 0 or any(
        [client_ip == whitelist_ip.ip_address for whitelist_ip in whitelist_ips]
    ):
        return current_user
    else:
        raise HTTPException(
            status_code=403, detail="Not Allowed IP: " + client_ip)
