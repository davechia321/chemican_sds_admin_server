import time

from clerk_backend_api import Clerk, QueryParamStatus, models

from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

clerk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)
logger = CloudLogger()


def with_backoff(func, attempts=0, max_attempts=5):
    try:
        return func()
    except models.ClerkErrors as e:
        # Re-raise ClerkErrors without wrapping so they can be caught by callers
        raise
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
    If a user with the same email already exists in Clerk, deletes it first and retries.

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
    except models.ClerkErrors as e:
        # Check if error is due to email already existing
        # ClerkErrors.data is a dict with 'errors' key containing list of error objects
        errors = e.data.get('errors', []) if hasattr(e, 'data') and isinstance(e.data, dict) else []
        if any(error.get("code") == "form_identifier_exists" for error in errors):
            logger.log("warning", f"Email {email} already exists in Clerk. Attempting to delete existing user and retry.")
            try:
                # Delete existing Clerk user by email
                delete_clerk_user_by_email(email)
                # Retry creating the user
                return with_backoff(lambda: clerk.users.create(request={
                    "external_id": user_uuid,
                    "email_address": [email],
                    "password_digest": hashed_password,
                    "password_hasher": "bcrypt",
                    "public_metadata": {"company_id": company_uuid},
                }))
            except Exception as retry_error:
                logger.log_exception(retry_error)
                raise
        else:
            logger.log_exception(e)
            raise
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


def delete_clerk_user_by_email(email: str):
    """
    Deletes the Clerk user with the given email address.
    Used to clean up orphaned Clerk users that don't have corresponding database records.

    Args:
        email (str): The email address of the user to be deleted.
    """
    try:
        def delete():
            # Search for user by email
            clerk_users = with_backoff(lambda: clerk.users.list(
                request={"email_address": [email]}))
            if not clerk_users:
                logger.log(
                    "info", f"No Clerk user found with email: {email}")
                return None
            # Delete all users with this email (should typically be just one)
            for clerk_user in clerk_users:
                logger.log("info", f"Deleting Clerk user {clerk_user.id} with email {email}")
                with_backoff(lambda: clerk.users.delete(user_id=clerk_user.id))
            return None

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


def disable_mfa_for_company_users(user_uuids: list[str]) -> dict[str, any]:
    """
    Disables MFA for multiple Clerk users with the given user UUIDs.
    This is used when SAML is enabled for a company, as 2FA conflicts with SAML authentication.

    Args:
        user_uuids (list[str]): The list of UUIDs of the users to disable MFA for.
        
    Returns:
        dict: Summary of operation results including success/failure counts and details
    """
    if not user_uuids:
        return {"success": True, "total_users": 0, "disabled_count": 0, "failed_count": 0, "not_found_count": 0}
    
    # First, get all clerk users by batching UUIDs into chunks of 100
    all_clerk_users = []
    max_ids_per_request = 100  # Maximum external_ids allowed by Clerk API
    failed_batches = []

    # Process user_uuids in batches of 100
    for i in range(0, len(user_uuids), max_ids_per_request):
        uuid_batch = user_uuids[i:i + max_ids_per_request]
        
        try:
            clerk_users = with_backoff(lambda: clerk.users.list(
                request={"external_id": uuid_batch, "limit": 500}
            ))

            if clerk_users:
                all_clerk_users.extend(clerk_users)
                
        except Exception as e:
            logger.log("error", f"Failed to fetch user batch {i//max_ids_per_request + 1}: {uuid_batch}")
            logger.log_exception(e)
            failed_batches.extend(uuid_batch)
            continue

    # Log if some users weren't found
    found_user_ids = {user.external_id for user in all_clerk_users}
    not_found_uuids = set(user_uuids) - found_user_ids
    not_found_count = len(not_found_uuids)
    
    if not_found_count > 0:
        logger.log(
            "warning",
            f"Some Clerk users not found for MFA disable. Expected {len(user_uuids)} users, "
            f"but found {len(all_clerk_users)}. Missing UUIDs: {not_found_uuids}. "
            f"This could mean that Clerk is not in sync with the user database."
        )

    # Now disable MFA for each found user
    disabled_count = 0
    failed_users = []
    
    for clerk_user in all_clerk_users:
        try:
            with_backoff(lambda: clerk.users.disable_mfa(user_id=clerk_user.id))
            disabled_count += 1
        except Exception as e:
            failed_users.append(clerk_user.external_id)
            logger.log("error", f"Failed to disable MFA for user {clerk_user.external_id}")
            logger.log_exception(e)
            continue

    # Log final summary
    logger.log("info", f"MFA disable completed. Disabled: {disabled_count}, Failed: {len(failed_users)}, Not found: {not_found_count}")
    
    return {
        "success": len(failed_users) == 0 and not_found_count == 0,
        "total_users": len(user_uuids),
        "disabled_count": disabled_count,
        "failed_count": len(failed_users),
        "not_found_count": not_found_count,
        "failed_users": failed_users,
        "not_found_users": list(not_found_uuids),
        "failed_batches": failed_batches
    }
