from app.api.api_v1.endpoints.admin import assistant_log as admin_assistant_log
from app.api.api_v1.endpoints.admin import \
    assistant_log_assort as admin_assistant_log_assort
from app.api.api_v1.endpoints.admin import \
    assistant_log_cannot_analysis as admin_assistant_log_cannot_analysis
from app.api.api_v1.endpoints.admin import \
    assistant_log_cross_check as admin_assistant_log_cross_check
from app.api.api_v1.endpoints.admin import \
    assistant_log_cross_check_comment as \
    admin_assistant_log_cross_check_comment
from app.api.api_v1.endpoints.admin import company as admin_company
from app.api.api_v1.endpoints.admin import dynamic_list as admin_dynamic_list
from app.api.api_v1.endpoints.admin import \
    dynamic_list_result as admin_dynamic_list_result
from app.api.api_v1.endpoints.admin import login as admin_login
from app.api.api_v1.endpoints.admin import pdf_analysis as admin_pdf_analysis
from app.api.api_v1.endpoints.admin import sds as admin_sds
from app.api.api_v1.endpoints.admin import sds_section as admin_sds_section
from app.api.api_v1.endpoints.admin import sds_type as admin_sds_type
from app.api.api_v1.endpoints.admin import users as admin_user
from app.api.api_v1.endpoints.general import (company, create_simple,
                                              dynamic_list,
                                              dynamic_list_result, info, login,
                                              sds, signup, stripe, users,
                                              utils)
from app.core.config import settings
from fastapi import APIRouter

api_router = APIRouter()
# general用API
api_router.include_router(
    create_simple.router, prefix="/create_simple", tags=["create_simple"]
)
api_router.include_router(signup.router, prefix="/signup", tags=["signup"])
api_router.include_router(info.router, prefix="/info", tags=["info"])
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(sds.router, prefix="/sdses", tags=["sdses"])
api_router.include_router(company.router, prefix="/companies", tags=["companies"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(dynamic_list.router, prefix="/dynamic_lists", tags=["dynamic_lists"])
api_router.include_router(dynamic_list_result.router, prefix="/dynamic_list_results", tags=["dynamic_list_results"])

if settings.ENV == "development" or settings.ENV == "test" or settings.ENV == "stg":
    api_router.include_router(stripe.router, prefix="/stripe", tags=["stripe"])
    # api_router.include_router(webhook.router, prefix="/webhooks", tags=["webhooks"])

# admin用API
api_router.include_router(
    admin_company.router, prefix="/admin/companies", tags=["admin_companies"]
)
api_router.include_router(admin_sds.router, prefix="/admin/sdses", tags=["sdses"])
api_router.include_router(admin_sds_section.router, prefix="/admin/sdses", tags=["sdses"])
api_router.include_router(admin_user.router, prefix="/admin/users", tags=["users"])
api_router.include_router(admin_login.router, prefix="/admin", tags=["login"])
api_router.include_router(
    admin_sds_type.router, prefix="/admin/sds_types", tags=["sds_types"]
)
api_router.include_router(
    admin_dynamic_list.router, prefix="/admin/dynamic_lists", tags=["dynamic_lists"]
)
api_router.include_router(
    admin_dynamic_list_result.router, prefix="/admin/dynamic_list_results", tags=["dynamic_list_results"]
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
    admin_assistant_log_cross_check_comment.router,
    prefix="/admin/assistant/log/cross/check/comments",
    tags=["admin_assistant_log_cross_check_comments"],
)
api_router.include_router(
    admin_assistant_log_assort.router,
    prefix="/admin/assistant/log/assorts",
    tags=["admin_assistant_log_assorts"],
)
api_router.include_router(
    admin_assistant_log_cannot_analysis.router,
    prefix="/admin/assistant/log/cannot/analysis",
    tags=["admin_assistant_log_cannot_analysis"],
)
api_router.include_router(
    admin_pdf_analysis.router,
    prefix="/admin/pdf/analysis",
    tags=["admin_pdf_analysis"],
)
