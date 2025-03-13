from typing import Optional

from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str


class OktaToken(BaseModel):
    state_token: str
    factor_id: str
    token_type: str


class OktaApprove(BaseModel):
    okta_login: str


class TokenPayload(BaseModel):
    sub: Optional[str] = None
    jti: Optional[str] = None
