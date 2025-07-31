import time
from clerk_backend_api import Clerk, models, QueryParamStatus
from clerk_backend_api.jwks_helpers import authenticate_request, verify_token

from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

clerk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)
logger = CloudLogger()


def with_backoff(func, attempts=0, max_attempts=5):
    try:
        return func()
    except models.SDKError as e:
        if e.status_code == 429 and attempts < max_attempts:
            retry_after = 10
            if e.raw_response and e.raw_response.headers.get("Retry-After"):
                try:
                    retry_after = int(e.raw_response.headers["Retry-After"])
                except ValueError:
                    pass
            logger.log(
                "debug", f"Rate limited. Retrying after {retry_after}s (attempt {attempts + 1})")
            time.sleep(retry_after)
            return with_backoff(func, attempts + 1, max_attempts)
        logger.log_exception(e)
        raise
    except Exception as e:
        raise


def update_clerk_user_password(user_uuid: str, hashed_password: str):
    """
    Updates the Clerk user with the given user UUID and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be updated.
        hashed_password (str): The hashed password to be set for the user.
    """
    try:
        clerk_users = with_backoff(lambda: clerk.users.list(
            request={"external_id": [user_uuid]}))
        if not clerk_users:
            logger.log(
                "warning", f"No Clerk user found with UUID: {user_uuid}; This is not expected, and could mean that Clerk is not in sync with the user database.")
            return None
        clerk_user = clerk_users[0]
        res = with_backoff(lambda: clerk.users.update(
            user_id=clerk_user.id,
            password_digest=hashed_password,
            password_hasher="bcrypt",
            sign_out_of_other_sessions=True
        ))
        return res
    except Exception as e:
        logger.log_exception(e)
        raise


def update_clerk_user_company_id(user_uuid: str, company_uuid: str):
    """
    Updates the Clerk user's company ID with the given user UUID.

    Args:
        user_uuid (str): The UUID of the user to be updated.
        company_uuid (str): The new company UUID to be set for the user.
    """
    def update():
        clerk_users = with_backoff(lambda: clerk.users.list(
            request={"external_id": [user_uuid]}))
        if not clerk_users:
            logger.log(
                "warning", f"No Clerk user found with UUID: {user_uuid}; This is not expected, and could mean that Clerk is not in sync with the user database.")
            return None
        clerk_user = clerk_users[0]
        return with_backoff(lambda: clerk.users.update(user_id=clerk_user.id, public_metadata={"company_id": company_uuid}))

    return with_backoff(update)


def create_clerk_user(user_uuid: str, company_uuid: str, email: str, hashed_password: str):
    """
    Creates a new Clerk user with the given user UUID, email, and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be created.
        email (str): The email of the user to be created.
        hashed_password (str): The hashed password to be set for the user.
    """
    try:
        return with_backoff(lambda: clerk.users.create(request={
            "external_id": user_uuid,
            "email_address": [email],
            "password_digest": hashed_password,
            "password_hasher": "bcrypt",
            "public_metadata": {"company_id": company_uuid},
        }))
    except Exception as e:
        logger.log_exception(e)
        raise


def delete_clerk_user(user_uuid: str):
    """
    Deletes the Clerk user with the given user UUID.

    Args:
        user_uuid (str): The UUID of the user to be deleted.
    """
    try:
        def delete():
            clerk_users = with_backoff(lambda: clerk.users.list(
                request={"external_id": [user_uuid]}))
            if not clerk_users:
                logger.log(
                    "warning", f"No Clerk user found with UUID: {user_uuid}; This is not expected, and could mean that Clerk is not in sync with the user database.")
                return None
            clerk_user = clerk_users[0]
            return with_backoff(lambda: clerk.users.delete(user_id=clerk_user.id))

        return with_backoff(delete)
    except Exception as e:
        logger.log_exception(e)
        raise


def delete_clerk_users(user_uuids: list[str]):
    """
    Deletes multiple Clerk users with the given user UUIDs.

    Args:
        user_uuids (list[str]): The list of UUIDs of the users to be deleted.
    """
    for user_uuid in user_uuids:
        try:
            delete_clerk_user(user_uuid)
        except Exception as e:
            logger.log("error", f"Failed to delete user {user_uuid}")
            logger.log_exception(e)
            continue


def logout_clerk_users(user_uuids: list[str]):
    """
    Logs out multiple Clerk users with the given user UUIDs.

    Args:
        user_uuids (list[str]): The list of UUIDs of the users to be logged out.
    """
    # First, get all clerk users by batching UUIDs into chunks of 100
    all_clerk_users = []
    max_ids_per_request = 100  # Maximum external_ids allowed by Clerk API

    # Process user_uuids in batches of 100
    for i in range(0, len(user_uuids), max_ids_per_request):
        uuid_batch = user_uuids[i:i + max_ids_per_request]

        clerk_users = with_backoff(lambda: clerk.users.list(
            request={"external_id": uuid_batch, "limit": 500}
        ))

        if clerk_users:
            all_clerk_users.extend(clerk_users)

    # Log if some users weren't found
    if len(all_clerk_users) != len(user_uuids):
        not_found_uuids = set(user_uuids) - \
            {user.external_id for user in all_clerk_users}
        logger.log(
            "warning",
            f"Some Clerk users not found. Expected {len(user_uuids)} users, "
            f"but found {len(all_clerk_users)}. Missing UUIDs: {not_found_uuids}. "
            f"This could mean that Clerk is not in sync with the user database."
        )

    # Now logout each found user
    for clerk_user in all_clerk_users:
        try:
            # Get all active sessions for this user
            sessions = with_backoff(lambda: clerk.sessions.list(
                user_id=clerk_user.id,
                status=QueryParamStatus.ACTIVE,
                limit=500  # 500 being the maximum and assuming that no user will have more than 500 active sessions
            ))

            # Log if 500 sessions are found, which is the maximum allowed by Clerk
            if len(sessions) == 500:
                logger.log(
                    "warning", f"User {clerk_user.external_id} had 500 or more active sessions, not all sessions may be revoked.")

            # Revoke all sessions one by one, with backoff to handle rate limits
            for session in sessions:
                with_backoff(lambda: clerk.sessions.revoke(
                    session_id=session.id))

        except Exception as e:
            logger.log(
                "error", f"Failed to logout user {clerk_user.external_id}")
            logger.log_exception(e)
            continue

    return True
