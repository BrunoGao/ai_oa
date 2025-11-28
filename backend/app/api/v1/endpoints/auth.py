"""
Authentication endpoints
认证相关接口：登录、注册、刷新token等
"""
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.config import settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    verify_password,
    get_password_hash,
    validate_refresh_token,
)
from app.core.response import success, error
from app.core.exceptions import UnauthorizedException, BadRequestException, NotFoundException
from app.core.logging import get_logger
from app.models.user import User, Organization
from app.schemas.auth import (
    LoginRequest,
    TokenResponse,
    RefreshTokenRequest,
    UserRegisterRequest,
    UserResponse,
    ChangePasswordRequest,
)
from app.api.deps import CurrentUser

router = APIRouter()
logger = get_logger(__name__)


@router.post("/login", response_model=dict)
async def login(
    login_data: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    User login

    Returns access token and refresh token
    """
    # Find user by username or email
    query = select(User).where(
        (User.username == login_data.username) | (User.email == login_data.username),
        User.is_deleted == 0,
    )
    result = await db.execute(query)
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("用户名或密码错误")

    # Verify password
    if not verify_password(login_data.password, user.hashed_password):
        raise UnauthorizedException("用户名或密码错误")

    # Check if user is active
    if not user.is_active:
        raise UnauthorizedException("用户已被禁用")

    # Get user roles and permissions
    roles = [role.code for role in user.roles]
    permissions = []
    for role in user.roles:
        permissions.extend([perm.code for perm in role.permissions])

    # Create access token
    access_token = create_access_token(
        subject=str(user.id),
        additional_claims={
            "user_id": user.id,
            "username": user.username,
            "org_id": user.org_id,
            "roles": roles,
            "is_superuser": user.is_superuser,
        },
    )

    # Create refresh token
    refresh_token = create_refresh_token(subject=str(user.id))

    # Update last login time
    from datetime import datetime
    user.last_login = datetime.utcnow()
    await db.commit()

    logger.info(f"User logged in: {user.username} (id={user.id})")

    return success(
        data={
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.access_token_expire_minutes * 60,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "full_name": user.full_name,
                "org_id": user.org_id,
                "roles": roles,
                "permissions": list(set(permissions)),  # Remove duplicates
                "is_superuser": user.is_superuser,
            },
        },
        message="登录成功",
    )


@router.post("/refresh", response_model=dict)
async def refresh_token(
    refresh_data: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Refresh access token using refresh token
    """
    # Validate refresh token
    payload = validate_refresh_token(refresh_data.refresh_token)

    if not payload:
        raise UnauthorizedException("无效的刷新令牌")

    user_id = payload.get("sub")

    # Get user
    query = select(User).where(
        User.id == int(user_id),
        User.is_deleted == 0,
        User.is_active == True,
    )
    result = await db.execute(query)
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("用户不存在或已被禁用")

    # Get user roles and permissions
    roles = [role.code for role in user.roles]
    permissions = []
    for role in user.roles:
        permissions.extend([perm.code for perm in role.permissions])

    # Create new access token
    access_token = create_access_token(
        subject=str(user.id),
        additional_claims={
            "user_id": user.id,
            "username": user.username,
            "org_id": user.org_id,
            "roles": roles,
            "is_superuser": user.is_superuser,
        },
    )

    logger.info(f"Token refreshed for user: {user.username} (id={user.id})")

    return success(
        data={
            "access_token": access_token,
            "token_type": "bearer",
            "expires_in": settings.access_token_expire_minutes * 60,
        },
        message="令牌刷新成功",
    )


@router.post("/register", response_model=dict)
async def register(
    register_data: UserRegisterRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    User registration
    """
    # Check if username exists
    query = select(User).where(User.username == register_data.username, User.is_deleted == 0)
    result = await db.execute(query)
    if result.scalar_one_or_none():
        raise BadRequestException("用户名已存在")

    # Check if email exists
    query = select(User).where(User.email == register_data.email, User.is_deleted == 0)
    result = await db.execute(query)
    if result.scalar_one_or_none():
        raise BadRequestException("邮箱已被注册")

    # Get organization by code
    query = select(Organization).where(
        Organization.code == register_data.org_code,
        Organization.is_deleted == 0,
    )
    result = await db.execute(query)
    org = result.scalar_one_or_none()

    if not org:
        raise NotFoundException(f"组织不存在: {register_data.org_code}")

    # Create user
    user = User(
        username=register_data.username,
        email=register_data.email,
        hashed_password=get_password_hash(register_data.password),
        full_name=register_data.full_name,
        phone=register_data.phone,
        org_id=org.id,
        is_active=True,
        is_superuser=False,
        create_user="system",
        create_user_id=0,
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    logger.info(f"New user registered: {user.username} (id={user.id}, org_id={user.org_id})")

    return success(
        data={
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "org_id": user.org_id,
        },
        message="注册成功",
    )


@router.get("/me", response_model=dict)
async def get_current_user_info(
    current_user: CurrentUser,
):
    """
    Get current user information
    """
    # Get roles and permissions
    roles = [role.code for role in current_user.roles]
    permissions = []
    for role in current_user.roles:
        permissions.extend([perm.code for perm in role.permissions])

    return success(
        data={
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "full_name": current_user.full_name,
            "phone": current_user.phone,
            "is_active": current_user.is_active,
            "is_superuser": current_user.is_superuser,
            "org_id": current_user.org_id,
            "org_name": current_user.organization.name if current_user.organization else None,
            "roles": roles,
            "permissions": list(set(permissions)),
            "last_login": current_user.last_login.isoformat() if current_user.last_login else None,
        },
        message="获取用户信息成功",
    )


@router.post("/change-password", response_model=dict)
async def change_password(
    password_data: ChangePasswordRequest,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    """
    Change password for current user
    """
    # Verify old password
    if not verify_password(password_data.old_password, current_user.hashed_password):
        raise BadRequestException("旧密码错误")

    # Update password
    current_user.hashed_password = get_password_hash(password_data.new_password)
    current_user.update_user = current_user.username
    current_user.update_user_id = current_user.id

    await db.commit()

    logger.info(f"Password changed for user: {current_user.username} (id={current_user.id})")

    return success(message="密码修改成功")


@router.post("/logout", response_model=dict)
async def logout(current_user: CurrentUser):
    """
    User logout

    Note: Since we're using stateless JWT, this is mainly for logging purposes.
    In production, you might want to implement token blacklisting.
    """
    logger.info(f"User logged out: {current_user.username} (id={current_user.id})")

    return success(message="登出成功")
