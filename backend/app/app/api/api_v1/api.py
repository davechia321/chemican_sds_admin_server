from fastapi import APIRouter

from app.api.api_v1.endpoints.admin import (
    assistant_log_cross_check as admin_assistant_log_cross_check,
    assistant_log as admin_assistant_log,
    assistant_log_assort as admin_assistant_log_assort,
    assistant_log_cannot_analysis as admin_assistant_log_cannot_analysis,
    assistant_log_skip as admin_assistant_log_skip,
    login as admin_login,
    company as admin_company,
    sds as admin_sds,
    sds_type as admin_sds_type,
    users as admin_user,
)
from app.api.api_v1.endpoints.general import (
    company,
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
api_router.include_router(sds.router, prefix="/sdses", tags=["sdses"])
api_router.include_router(company.router, prefix="/companies", tags=["companies"])

if settings.ENV == "development" or settings.ENV == "test" or settings.ENV == "stg":
    api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
    api_router.include_router(stripe.router, prefix="/stripe", tags=["stripe"])
    # api_router.include_router(webhook.router, prefix="/webhooks", tags=["webhooks"])

# admin用API
api_router.include_router(
    admin_company.router, prefix="/admin/companies", tags=["admin_companies"]
)
api_router.include_router(admin_sds.router, prefix="/admin/sdses", tags=["sdses"])
api_router.include_router(admin_user.router, prefix="/admin/users", tags=["users"])
api_router.include_router(admin_login.router, prefix="/admin", tags=["login"])
api_router.include_router(
    admin_sds_type.router, prefix="/admin/sds_types", tags=["sds_types"]
)
api_router.include_router(
    admin_assistant_log.router,
    prefix="/admin/assistant/logs",
    tags=["admin_assistant_logs"],
)
api_router.include_router(
    admin_assistant_log_cross_check.router,
    prefix="/admin/assistant/log/cross/checks",
    tags=["admin_assistant_log_cross_checks"],
)

api_router.include_router(
    admin_assistant_log_assort.router,
    prefix="/admin/assistant/log/assorts",
    tags=["admin_assistant_log_assorts"],
)
api_router.include_router(
    admin_assistant_log_skip.router,
    prefix="/admin/assistant/log/skips",
    tags=["admin_assistant_log_skips"],
)
api_router.include_router(
    admin_assistant_log_cannot_analysis.router,
    prefix="/admin/assistant/log/cannot/analysis",
    tags=["admin_assistant_log_cannot_analysis"],
)