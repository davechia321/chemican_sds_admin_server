from fastapi import APIRouter

from app.api.api_v1.endpoints.admin import (
    assistant_log as admin_assistant_log,
    login as admin_login,
    company as admin_company,
    file as admin_file,
    sds as admin_sds,
)
from app.api.api_v1.endpoints.general import (
    company,
    file,
    info,
    login,
    sds,
    signup,
    stripe,
    users,
    utils,
    webhook,
)
from app.core.config import settings

api_router = APIRouter()
# general用API
api_router.include_router(signup.router, prefix="/signup", tags=["signup"])
api_router.include_router(info.router, prefix="/info", tags=["info"])
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(file.router, prefix="/files", tags=["files"])
api_router.include_router(sds.router, prefix="/sds", tags=["sds"])
api_router.include_router(company.router, prefix="/companies", tags=["companies"])

if settings.ENV == "development" or settings.ENV == "test" or settings.ENV == "stg":
    api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
    api_router.include_router(stripe.router, prefix="/stripe", tags=["stripe"])
    api_router.include_router(webhook.router, prefix="/webhooks", tags=["webhooks"])

# admin用API
api_router.include_router(
    admin_company.router, prefix="/admin/companies", tags=["admin_companies"]
)
api_router.include_router(
    admin_file.router, prefix="/admin/files", tags=["admin_files"]
)
api_router.include_router(admin_sds.router, prefix="/admin/sds", tags=["sds"])
api_router.include_router(admin_login.router, prefix="/admin", tags=["login"])
api_router.include_router(
    admin_assistant_log.router, prefix="/admin/assistant_users", tags=["admin_assistant_users"]
)
