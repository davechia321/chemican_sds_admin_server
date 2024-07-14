from typing import List
from app.core.config import settings
from okta.client import Client as OktaClient


async def is_group_user(group_id_list: List[str], user_id: str) -> bool:
    _is_group_user = False

    async with OktaClient(dict(
        orgUrl=settings.OKTA_AUDIENCE,
        token=settings.OKTA_API_KEY,
    )) as client:
        user_groups, _, _ = await client.list_user_groups(user_id)
        for user_group in user_groups:
            for group_id in group_id_list:
                if user_group.id == group_id:
                    _is_group_user = True

    return _is_group_user
