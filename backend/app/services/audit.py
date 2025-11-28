"""
Audit log service
审计日志服务 - 记录和查询审计日志
"""
from typing import Optional
from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit import AuditLog
from app.core.logging import get_logger

logger = get_logger(__name__)


async def create_audit_log(
    db: AsyncSession,
    user_id: int,
    username: str,
    org_id: int,
    action: str,
    module: str,
    resource_type: Optional[str] = None,
    resource_id: Optional[int] = None,
    before_data: Optional[dict] = None,
    after_data: Optional[dict] = None,
    description: Optional[str] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> AuditLog:
    """
    Create audit log entry

    Args:
        db: Database session
        user_id: User ID who performed the action
        username: Username who performed the action
        org_id: Organization ID
        action: Action type (create/update/delete/login/logout/export etc.)
        module: Module name (user/meeting/health/report etc.)
        resource_type: Resource type (User/Meeting/HealthRecord etc.)
        resource_id: Resource ID
        before_data: Data before the operation
        after_data: Data after the operation
        description: Additional description
        ip_address: IP address
        user_agent: User agent string

    Returns:
        Created audit log entry

    Example:
        await create_audit_log(
            db=db,
            user_id=current_user.id,
            username=current_user.username,
            org_id=current_user.org_id,
            action="create",
            module="user",
            resource_type="User",
            resource_id=new_user.id,
            after_data={"username": "zhangsan", "email": "zhangsan@example.com"},
            description="创建新用户",
        )
    """
    audit_log = AuditLog(
        user_id=user_id,
        username=username,
        org_id=org_id,
        action=action,
        module=module,
        resource_type=resource_type,
        resource_id=resource_id,
        before_data=before_data,
        after_data=after_data,
        description=description,
        ip_address=ip_address,
        user_agent=user_agent,
        create_user=username,
        create_user_id=user_id,
    )

    db.add(audit_log)
    await db.flush()

    logger.info(
        f"Audit log created: user={username} (id={user_id}), "
        f"action={action}, module={module}, resource_id={resource_id}"
    )

    return audit_log


async def create_audit_log_from_request(
    db: AsyncSession,
    request: Request,
    user_id: int,
    username: str,
    org_id: int,
    action: str,
    module: str,
    resource_type: Optional[str] = None,
    resource_id: Optional[int] = None,
    before_data: Optional[dict] = None,
    after_data: Optional[dict] = None,
    description: Optional[str] = None,
) -> AuditLog:
    """
    Create audit log from FastAPI request

    Automatically extracts IP address and user agent from request

    Args:
        request: FastAPI Request object
        ... other args same as create_audit_log

    Returns:
        Created audit log entry

    Example:
        @router.post("/users")
        async def create_user(
            request: Request,
            user_data: UserCreate,
            current_user: User = Depends(get_current_user),
            db: AsyncSession = Depends(get_db),
        ):
            # Create user...
            new_user = ...

            # Create audit log
            await create_audit_log_from_request(
                db=db,
                request=request,
                user_id=current_user.id,
                username=current_user.username,
                org_id=current_user.org_id,
                action="create",
                module="user",
                resource_type="User",
                resource_id=new_user.id,
                after_data=new_user.to_dict(),
            )
    """
    # Extract IP address (handle proxy headers)
    ip_address = request.client.host if request.client else None
    if "x-forwarded-for" in request.headers:
        ip_address = request.headers["x-forwarded-for"].split(",")[0].strip()
    elif "x-real-ip" in request.headers:
        ip_address = request.headers["x-real-ip"]

    # Extract user agent
    user_agent = request.headers.get("user-agent")

    return await create_audit_log(
        db=db,
        user_id=user_id,
        username=username,
        org_id=org_id,
        action=action,
        module=module,
        resource_type=resource_type,
        resource_id=resource_id,
        before_data=before_data,
        after_data=after_data,
        description=description,
        ip_address=ip_address,
        user_agent=user_agent,
    )


# Audit action constants
class AuditAction:
    """Audit action type constants"""

    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    LOGIN = "login"
    LOGOUT = "logout"
    EXPORT = "export"
    IMPORT = "import"
    VIEW = "view"
    DOWNLOAD = "download"
    UPLOAD = "upload"
    APPROVE = "approve"
    REJECT = "reject"
    SUBMIT = "submit"
    CANCEL = "cancel"
