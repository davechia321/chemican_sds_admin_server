import random
import string
import uuid
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from jose import jwt
from passlib.context import CryptContext
from okta_jwt_verifier import AccessTokenVerifier, BaseJWTVerifier
from typing import Any, Optional

from sqlalchemy.orm import Session

from app import crud
from app.core.config import settings
from app.schemas import UsedUserTokenCreate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


ALGORITHM = "HS256"


def generate_jwt_token(
    db: Session,
    user_uuid: str,
    company_id: str,
    used_token_type: int,
    delta: timedelta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS),
    token_type: str = "access_token",  # or "refresh_token"
    issuer: str = settings.ORIGIN_URL,
) -> str:
    now = datetime.now(timezone.utc)
    expires = now + delta
    exp = int(expires.timestamp())
    token_uuid = str(uuid.uuid4())

    if user_uuid != settings.BOT_USER_UUID:
        crud.used_user_token.create(
            db,
            obj_in=UsedUserTokenCreate(
                id=token_uuid,
                user_id=user_uuid,
                company_id=company_id,
                type=used_token_type,
                expired_at=expires
            )
        )
        db.flush()

    encoded_jwt = jwt.encode(
        {
            "iss": issuer,
            "exp": exp,
            "nbf": now,
            "sub": user_uuid,
            "iat": now,
            "typ": token_type,
            "jti": token_uuid,
        },
        settings.SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return encoded_jwt


async def verify_okta_token(token: Optional[str]) -> Optional[Any]:
    if token:
        jwt_verifier = AccessTokenVerifier(
            issuer=settings.OKTA_CLIENT_ID,
            audience=settings.OKTA_AUDIENCE,
        )
        await jwt_verifier.verify(token)

        jwt_verifier = BaseJWTVerifier(
            issuer=settings.OKTA_ISSUER,
            client_id=settings.OKTA_CLIENT_ID,
            audience=settings.OKTA_AUDIENCE,
        )
        headers, claims, signing_input, signature = jwt_verifier.parse_token(token)
        if claims.get("cid", "") != settings.OKTA_CLIENT_ID:
            raise HTTPException(status_code=403, detail="Invalid Token Header")

        return (headers, claims, signing_input, signature)
    else:
        raise HTTPException(status_code=403, detail="Invalid Token Header")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def get_random_password_string(length: int):
    # A-Za-z0-9!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~の中からランダムにlength文字選択してパスワードを生成する
    # 半角大文字、小文字、数字、記号をそれぞれ1文字以上含む
    pass_chars = string.ascii_letters + string.digits + string.punctuation
    password = random.choice(string.ascii_lowercase)
    password += random.choice(string.ascii_uppercase)
    password += random.choice(string.digits)
    password += random.choice(string.punctuation)

    for i in range(length - 4):
        password += random.choice(pass_chars)

    password_list = list(password)
    random.SystemRandom().shuffle(password_list)
    password = ''.join(password_list)
    return password
