from .crud_assistant_log import assistant_log  # noqa
from .crud_assistant_log_assort import assistant_log_assort  # noqa
from .crud_assistant_log_cannot_analysis import \
    assistant_log_cannot_analysis  # noqa
from .crud_assistant_log_cross_check import assistant_log_cross_check  # noqa
from .crud_assistant_log_cross_check_comment import \
    assistant_log_cross_check_comment  # noqa
from .crud_assistant_log_section8 import assistant_log_section8  # noqa
from .crud_company import company
from .crud_department import department  # noqa
from .crud_department_user import department_user  # noqa
from .crud_dynamic_list import dynamic_list  # noqa
from .crud_dynamic_list_result import dynamic_list_result  # noqa
from .crud_sds import sds  # noqa
from .crud_sds_department import sds_department  # noqa
from .crud_sds_section import sds_section  # noqa
from .crud_sds_section_updated_by_ai import sds_section_update_by_ai  # noqa
from .crud_sds_type import sds_type  # noqa
from .crud_std_tag import sdsTag  # noqa
from .crud_storage import storage  # noqa
from .crud_tag import tag  # noqa
from .crud_user import user  # noqa
from .crud_user_reanalysis_comment import user_reanalysis_comment  # noqa
from .crud_whitelist_ip import whitelist_ip  # noqa

# For a new basic set of CRUD operations you could just do

# from .base import CRUDBase
# from app.models.item import Item
# from app.schemas.item import ItemCreate, ItemUpdate

# item = CRUDBase[Item, ItemCreate, ItemUpdate](Item)
