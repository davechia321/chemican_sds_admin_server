from pydantic import BaseModel
from datetime import datetime


# Base shared properties
class UserRecoveryCodeBase(BaseModel):
    user_id: str
    hashed_recovery_code: str
    is_used: bool


# Properties to receive on User Recovery Code creation
class UserRecoveryCodeCreate(BaseModel):
    user_id: str
    hashed_recovery_code: str
    is_used: bool
    pass


# Properties to receive on User Recovery Code update
class UserRecoveryCodeUpdate(UserRecoveryCodeBase):
    id: int
    pass


class UserRecoveryCodeIsUsedUpdate(UserRecoveryCodeBase):
    is_used: bool


# Properties shared by models stored in DB
class UserRecoveryCodeInDBBase(UserRecoveryCodeBase):
    created_at: datetime
    updated_at: datetime
    id: int

    class Config:
        orm_mode = True


# Properties to return to client
class UserRecoveryCode(UserRecoveryCodeInDBBase):
    pass


# Properties properties stored in DB
class UserRecoveryCodeInDB(UserRecoveryCodeInDBBase):
    pass


class UserRecoveryCodeResponse(UserRecoveryCodeBase):
    pass


class UserRecoveryCodeUpdateRequest(BaseModel):
    user_id: str
    hashed_recovery_code: str


class UserRecoveryCodeCreateRequest(BaseModel):
    user_id: str
    hashed_recovery_code: str
