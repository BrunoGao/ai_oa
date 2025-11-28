"""
API dependencies
API 依赖注入：数据库会话、当前用户、权限检查等
"""
from typing import Optional, Annotated
from fastapi import Depends, HTTPException, status, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.security import decode_access_token
from app.core.logging import get_logger, set_request_context
from app.core.exceptions import UnauthorizedException, ForbiddenException
from app.models.user import User

logger = get_logger(__name__)

# HTTP Bearer token security
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> User:
    """
    Get current authenticated user from JWT token

    Usage:
        @router.get("/me")
        async def get_me(current_user: User = Depends(get_current_user)):
            return current_user

    Raises:
        UnauthorizedException: If token is invalid or user not found
    """
    token = credentials.credentials

    # Decode token
    payload = decode_access_token(token)
    if not payload:
        raise UnauthorizedException("Invalid or expired token")

    # Get user_id from token
    user_id: str = payload.get("sub")
    if not user_id:
        raise UnauthorizedException("Invalid token payload")

    # Get user from database
    query = select(User).where(
        User.id == int(user_id),
        User.is_deleted == 0,
        User.is_active == True,
    )
    result = await db.execute(query)
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("User not found or inactive")

    # Set request context for logging
    set_request_context(
        request_id=payload.get("request_id", "unknown"),
        user_id=user.id,
        org_id=user.org_id,
    )

    logger.info(f"Authenticated user: {user.username} (id={user.id}, org_id={user.org_id})")

    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Get current active user

    Raises:
        ForbiddenException: If user is not active
    """
    if not current_user.is_active:
        raise ForbiddenException("Inactive user")

    return current_user


async def get_current_superuser(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Get current superuser

    Raises:
        ForbiddenException: If user is not a superuser
    """
    if not current_user.is_superuser:
        raise ForbiddenException("Superuser access required")

    return current_user


def require_permission(permission_code: str):
    """
    Dependency factory to check if user has required permission

    Usage:
        @router.post("/users")
        async def create_user(
            current_user: User = Depends(require_permission("user:create"))
        ):
            # User has "user:create" permission
            pass

    Args:
        permission_code: Permission code to check (e.g., "user:create", "report:read")

    Returns:
        Dependency function that checks permission

    Raises:
        ForbiddenException: If user doesn't have required permission
    """

    async def permission_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if not current_user.has_permission(permission_code):
            logger.warning(
                f"User {current_user.username} (id={current_user.id}) "
                f"attempted to access resource requiring permission: {permission_code}"
            )
            raise ForbiddenException(
                f"Permission required: {permission_code}"
            )

        return current_user

    return permission_checker


def require_role(role_code: str):
    """
    Dependency factory to check if user has required role

    Usage:
        @router.get("/admin/dashboard")
        async def admin_dashboard(
            current_user: User = Depends(require_role("admin"))
        ):
            # User has "admin" role
            pass

    Args:
        role_code: Role code to check (e.g., "admin", "user", "manager")

    Returns:
        Dependency function that checks role

    Raises:
        ForbiddenException: If user doesn't have required role
    """

    async def role_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if not current_user.has_role(role_code):
            logger.warning(
                f"User {current_user.username} (id={current_user.id}) "
                f"attempted to access resource requiring role: {role_code}"
            )
            raise ForbiddenException(
                f"Role required: {role_code}"
            )

        return current_user

    return role_checker


async def get_optional_user(
    authorization: Optional[str] = Header(None),
    db: AsyncSession = Depends(get_db),
) -> Optional[User]:
    """
    Get current user if authenticated, None otherwise

    Useful for endpoints that work for both authenticated and anonymous users

    Usage:
        @router.get("/public-data")
        async def get_public_data(
            current_user: Optional[User] = Depends(get_optional_user)
        ):
            if current_user:
                # Show personalized data
                pass
            else:
                # Show public data
                pass
    """
    if not authorization or not authorization.startswith("Bearer "):
        return None

    token = authorization.replace("Bearer ", "")
    payload = decode_access_token(token)

    if not payload:
        return None

    user_id = payload.get("sub")
    if not user_id:
        return None

    query = select(User).where(
        User.id == int(user_id),
        User.is_deleted == 0,
        User.is_active == True,
    )
    result = await db.execute(query)
    return result.scalar_one_or_none()


# Type aliases for cleaner code
CurrentUser = Annotated[User, Depends(get_current_user)]
CurrentActiveUser = Annotated[User, Depends(get_current_active_user)]
CurrentSuperUser = Annotated[User, Depends(get_current_superuser)]
OptionalUser = Annotated[Optional[User], Depends(get_optional_user)]
