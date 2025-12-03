from app.api.api_v1.endpoints.admin import assistant_log as admin_assistant_log
from app.api.api_v1.endpoints.admin import \
    assistant_log_assort as admin_assistant_log_assort
from app.api.api_v1.endpoints.admin import \
    assistant_log_cannot_analysis as admin_assistant_log_cannot_analysis
from app.api.api_v1.endpoints.admin import assistant_log_reanalysis as admin_assistant_log_reanalysis
from app.api.api_v1.endpoints.admin import assistant_log_reconfirmation as admin_assistant_log_reconfirmation
from app.api.api_v1.endpoints.admin import \
    assistant_log_cross_check as admin_assistant_log_cross_check
from app.api.api_v1.endpoints.admin import \
    assistant_log_cross_check_comment as \
    admin_assistant_log_cross_check_comment
from app.api.api_v1.endpoints.admin import company as admin_company
from app.api.api_v1.endpoints.admin import company_feature as admin_company_feature
from app.api.api_v1.endpoints.admin import dynamic_list as admin_dynamic_list
from app.api.api_v1.endpoints.admin import \
    dynamic_list_result as admin_dynamic_list_result
from app.api.api_v1.endpoints.admin import (
    dynamic_list_export as admin_dynamic_list_export,
    dynamic_list_template_category as admin_dynamic_list_template_category
)
from app.api.api_v1.endpoints.admin import \
    dynamic_list_label as admin_dynamic_list_label
from app.api.api_v1.endpoints.admin import \
    dynamic_list_template as admin_dynamic_list_template
from app.api.api_v1.endpoints.admin import related_link as admin_related_link
from app.api.api_v1.endpoints.admin import m_law as admin_m_law
from app.api.api_v1.endpoints.admin import \
    m_regulation as admin_m_regulation
from app.api.api_v1.endpoints.admin import \
    db_regulation as admin_db_regulation
from app.api.api_v1.endpoints.admin import login as admin_login
from app.api.api_v1.endpoints.admin import sds as admin_sds
from app.api.api_v1.endpoints.admin import sdses_export as admin_sdses_export
from app.api.api_v1.endpoints.admin import sds_type as admin_sds_type
from app.api.api_v1.endpoints.admin import users as admin_user
from app.api.api_v1.endpoints.admin import tool as admin_tool
from app.api.api_v1.endpoints.admin import custom_export as admin_custom_export
from app.api.middleware.access_log import lifespan
from fastapi import APIRouter

api_router = APIRouter()
# start access log middeware async process
api_router.lifespan_context = lifespan

# admin用API
api_router.include_router(
    admin_company.router, prefix="/admin/companies", tags=["admin_companies"]
)
api_router.include_router(
    admin_sdses_export.router, prefix="/admin/companies", tags=["admin_sdses_export"]
)
api_router.include_router(
    admin_company_feature.router, prefix="/admin/company_features", tags=["admin_company_features"]
)
api_router.include_router(admin_sds.router, prefix="/admin/sdses", tags=["sdses"])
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
    admin_dynamic_list_export.router, prefix="/admin/dynamic_list_export", tags=["dynamic_list_export"]
)
api_router.include_router(
    admin_dynamic_list_template_category.router,
    prefix="/admin/dynamiclist-categories",
    tags=["dynamiclist_categories"]
)
api_router.include_router(
    admin_dynamic_list_label.router,
    prefix="/admin/dynamiclist-labels",
    tags=["dynamiclist_labels"]
)
api_router.include_router(
    admin_dynamic_list_template.router,
    prefix="/admin/dynamiclist-templates",
    tags=["dynamiclist_templates"]
)
api_router.include_router(
    admin_related_link.router,
    prefix="/admin/related-links",
    tags=["related_links"]
)
api_router.include_router(
    admin_m_law.router,
    prefix="/admin/laws",
    tags=["laws"]
)
api_router.include_router(
    admin_m_regulation.router,
    prefix="/admin/regulations",
    tags=["regulations"]
)
api_router.include_router(
    admin_db_regulation.router,
    prefix="/admin/db-regulations",
    tags=["db_regulations"]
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
    admin_assistant_log_reconfirmation.router,
    prefix="/admin/assistant/log/reconfirmation",
    tags=["admin_assistant_log_reconfirmation"],
)
api_router.include_router(
    admin_assistant_log_reanalysis.router,
    prefix="/admin/assistant/logs/reanalysis",
    tags=["admin_assistant_log_reanalysis"],
)
api_router.include_router(admin_tool.router, prefix="/admin/tool", tags=["tool"])
api_router.include_router(
    admin_custom_export.router, prefix="/admin/custom-export-formats", tags=["custom_export"]
)
