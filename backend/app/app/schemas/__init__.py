# flake8: noqa
from pydantic import BaseModel

from .assistant_log import (
    AssistantLogBase,
    AssistantLogCreate,
    AssistantLogUpdate,
)
from .assistant_log_assort import AssistantLogAssortBase
from .assistant_log_assort import AssistantLogAssortCreate
from .assistant_log_cannot_analysis import (
    AssistantLogCannotAnalysisBase,
    AssistantLogCannotAnalysisCreate,
)
from .assistant_log_cross_check import (
    AssistantLogCrossCheckBase,
    AssistantLogCrossCheckCreate,
    AssistantLogCrossCheckUpdate,
)
from .assistant_log_cross_check_comment import (
    AssistantLogCrossCheckCommentBase,
    AssistantLogCrossCheckCommentCreate,
)
from .assistant_log_reanalysis import (
    AssistantLogReanalysisBase,
    AssistantLogReanalysisCreate,
    AssistantLogReanalysisUpdate,
    AssistantLogReanalysisResponse,
)
from .base import BaseSchema
from .blocked_user import BlockedUserBase, BlockedUserCreate, BlockedUserBulkCreate, BlockedUserUpdate
from .company import Company, CompanyCreate, CompanyInDBBase, CompanyUpdate
from .company_feature import CompanyFeatureResponse
from .company_feature_switch_schedule import (
    CompanyFeatureSwitchScheduleResponse,
    CompanyFeatureSwitchScheduleCreate,
    CompanyFeatureSwitchSchedulePatch
)
from .company_plan_schedule import (
    CompanyPlanSchedule,
    CompanyPlanScheduleCreate,
    CompanyPlanScheduleDelete,
    CompanyPlanScheduleInDBBase,
)
from .custom_export_format import (
    CustomExportFormatBase,
    CustomExportFormatCreate,
    CustomExportFormatResponse,
)
from .company_saml_connection import (
    CompanySAMLConnectionBase,
    CompanySAMLConnectionCreate,
    CompanySAMLConnectionUpdate,
)
from .department import DepartmentCreate, DepartmentResponse, DepartmentUpdate
from .department_user import DepartmentUserCreate
from .dynamic_list import DynamicList
from .dynamic_list import (
    DynamicListCreate,
    DynamicListInDBBase,
    DynamicListsWithTotal,
    DynamicListUpdate,
)
from .dynamic_list_result import DynamicListResult
from .dynamic_list_result import DynamicListResultCreate, DynamicListResultUpdate
from .dynamic_list_template_category import (
    DynamicListCategory,
    DynamicListCategoryCreate,
    DynamicListCategoryUpdate,
    DynamicListCategoriesWithTotal,
)
from .dynamic_list_label import (
    DynamicListLabel,
    DynamicListLabelCreate,
    DynamicListLabelUpdate,
    DynamicListLabelsWithTotal,
)
from .dynamic_list_template import (
    DynamicListTemplate,
    DynamicListTemplateCreate,
    DynamicListTemplateUpdate,
    DynamicListTemplatesWithTotal,
)
from .related_link import (
    RelatedLink,
    RelatedLinkCreate,
    RelatedLinkUpdate,
    RelatedLinksWithTotal,
)
from .m_law import MLaw, MLawCreate, MLawUpdate, MLawsWithTotal
from .m_regulation import MRegulation, MRegulationCreate, MRegulationUpdate, MRegulationsWithTotal
from .db_regulation import DbRegulation, DbRegulationCreate, DbRegulationUpdate, DbRegulationsWithTotal
from .ip_address import IpAddress
from .msg import Msg
from .permission import PermissionBase
from .role import RoleResponse
from .sds import (
    SdsBase,
    SdsCreate,
    SdsFile,
    SdsFileWithTag,
    SdsReanalysis,
    SdsUpdate,
    SdsUpdateStatusId,
)
from .sds_product import (
    SdsProductBase,
    SdsProductCreate,
    SdsProductResponse,
    SdsProductUpdate,
)
from .sds_section1 import SdsSection1ImporterBase
from .sds_section1 import (
    SdsSection1ImporterCreate,
    SdsSection1ImporterUpdate,
    SdsSection1ManufacturerBase,
    SdsSection1ManufacturerCreate,
    SdsSection1ManufacturerUpdate,
)
from .sds_section2 import (
    SdsSection2,
    SdsSection2Base,
    SdsSection2Create,
    SdsSection2Delete,
    SdsSection2Hazard,
    SdsSection2HazardBase,
    SdsSection2HazardCreate,
    SdsSection2HazardDelete,
    SdsSection2HazardUpdate,
    SdsSection2Update,
)
from .sds_section2_label import SdsSection2LabelBase
from .sds_section2_label import SdsSection2LabelCreate, SdsSection2LabelUpdate
from .sds_section3 import SdsSection3Base
from .sds_section3 import (
    SdsSection3CasBase,
    SdsSection3CasCreate,
    SdsSection3CasUpdate,
    SdsSection3Create,
    SdsSection3MaterialBase,
    SdsSection3MaterialCreate,
    SdsSection3MaterialUpdate,
    SdsSection3Update,
)
from .sds_section8 import SdsSection8ACGIHBase
from .sds_section8 import SdsSection8ACGIHCasBase
from .sds_section8 import (
    SdsSection8ACGIHCasCreate,
    SdsSection8ACGIHCasUpdate,
    SdsSection8ACGIHCreate,
    SdsSection8ACGIHMaterialBase,
    SdsSection8ACGIHMaterialCreate,
    SdsSection8ACGIHMaterialUpdate,
    SdsSection8ACGIHUpdate,
    SdsSection8Base,
    SdsSection8Create,
    SdsSection8DNELDMELBase,
    SdsSection8DNELDMELCasBase,
    SdsSection8DNELDMELCasCreate,
    SdsSection8DNELDMELCasUpdate,
    SdsSection8DNELDMELCreate,
    SdsSection8DNELDMELMaterialBase,
    SdsSection8DNELDMELMaterialCreate,
    SdsSection8DNELDMELMaterialUpdate,
    SdsSection8DNELDMELUpdate,
    SdsSection8JSOHBase,
    SdsSection8JSOHCasBase,
    SdsSection8JSOHCasCreate,
    SdsSection8JSOHCasUpdate,
    SdsSection8JSOHCreate,
    SdsSection8JSOHMaterialBase,
    SdsSection8JSOHMaterialCreate,
    SdsSection8JSOHMaterialUpdate,
    SdsSection8JSOHUpdate,
    SdsSection8Update,
)
from .sds_section9 import SdsSection9Base
from .sds_section9 import (
    SdsSection9BoilingPointBase,
    SdsSection9BoilingPointCreate,
    SdsSection9BoilingPointUpdate,
    SdsSection9Create,
    SdsSection9FlashPointBase,
    SdsSection9FlashPointCreate,
    SdsSection9FlashPointUpdate,
    SdsSection9Update,
)
from .sds_section14 import SdsSection14Base
from .sds_section14 import SdsSection14Create, SdsSection14Update
from .sds_section15 import SdsSection15CasCreate
from .sds_section15 import SdsSection15CasUpdate
from .sds_section15 import (
    SdsSection15Create,
    SdsSection15MaterialCreate,
    SdsSection15MaterialUpdate,
    SdsSection15Update,
)
from .sds_section_updated_by_ai import SdsSectionUpdatedByAiBase
from .sds_section_updated_by_ai import (
    SdsSectionUpdatedByAiCreate,
    SdsSectionUpdatedByAiResponse,
    SdsSectionUpdatedByAiUpdate,
)
from .sds_tag import SdsTagBase, SdsTagRequest
from .sds_type import SdsTypeBase, SdsTypeCreate, SdsTypeUpdate
from .tag import Tag, TagCreate, TagNameUpdate, TagUpdate
from .token import OktaApprove, OktaToken, Token, TokenPayload  # noqa
from .used_user_token import UsedUserTokenCreate
from .user import User, UserCreate, UserInDB, UserUpdate
from .admin_user import AdminUser, AdminUserCreate, AdminUserInDB, AdminUserUpdate
from .user_reanalysis_comment import UserReanalysisCommentBase
from .user_reanalysis_comment import UserReanalysisCommentCreate
from .user_reanalysis_comment import UserReanalysisCommentInDB
from .whitelist_ip import WhitelistIp, WhitelistIpCreate, WhitelistIpInDB
