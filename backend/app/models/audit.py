"""
Audit log model
审计日志模型 - 记录所有关键操作
"""
from sqlalchemy import String, BigInteger, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import BaseDBModel


class AuditLog(BaseDBModel):
    """
    Audit log for tracking all important operations

    记录内容：
    - 谁（user_id, username）
    - 在哪个组织（org_id）
    - 什么时间（create_time）
    - 做了什么操作（action）
    - 操作的模块/资源（module, resource_type, resource_id）
    - 操作前后的数据（before_data, after_data）
    - 操作的IP地址和User Agent

    Usage:
        audit_log = AuditLog(
            user_id=current_user.id,
            username=current_user.username,
            org_id=current_user.org_id,
            action="create",
            module="user",
            resource_type="User",
            resource_id=new_user.id,
            before_data=None,
            after_data={"username": "zhangsan", "email": "zhangsan@example.com"},
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0...",
            create_user=current_user.username,
            create_user_id=current_user.id,
        )
        db.add(audit_log)
    """

    __tablename__ = "audit_log"

    # Who
    user_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="操作用户ID")
    username: Mapped[str] = mapped_column(String(50), nullable=False, comment="操作用户名")

    # Which organization (multi-tenant)
    org_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="组织ID")

    # What action
    action: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True,
        comment="操作类型 (create/update/delete/login/logout/export等)"
    )

    # Which module/resource
    module: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True,
        comment="模块名称 (user/meeting/health/report等)"
    )

    resource_type: Mapped[str] = mapped_column(
        String(50),
        nullable=True,
        comment="资源类型 (User/Meeting/HealthRecord等)"
    )

    resource_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=True,
        index=True,
        comment="资源ID"
    )

    # Data changes
    before_data: Mapped[dict] = mapped_column(
        JSON,
        nullable=True,
        comment="操作前数据 (JSON格式)"
    )

    after_data: Mapped[dict] = mapped_column(
        JSON,
        nullable=True,
        comment="操作后数据 (JSON格式)"
    )

    # Request info
    ip_address: Mapped[str] = mapped_column(String(50), nullable=True, comment="IP地址")
    user_agent: Mapped[str] = mapped_column(Text, nullable=True, comment="User Agent")

    # Additional description
    description: Mapped[str] = mapped_column(Text, nullable=True, comment="操作描述")

    def __repr__(self) -> str:
        return f"<AuditLog(id={self.id}, user={self.username}, action={self.action}, module={self.module})>"
