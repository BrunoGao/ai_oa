"""
User, Role, Permission, Organization models
用户、角色、权限、组织模型
"""
from datetime import datetime
from typing import List
from sqlalchemy import String, Boolean, Table, Column, ForeignKey, BigInteger, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseDBModel


# Association tables for many-to-many relationships
user_roles = Table(
    "user_roles",
    BaseDBModel.metadata,
    Column("user_id", BigInteger, ForeignKey("user.id"), primary_key=True),
    Column("role_id", BigInteger, ForeignKey("role.id"), primary_key=True),
)

role_permissions = Table(
    "role_permissions",
    BaseDBModel.metadata,
    Column("role_id", BigInteger, ForeignKey("role.id"), primary_key=True),
    Column("permission_id", BigInteger, ForeignKey("permission.id"), primary_key=True),
)


class Organization(BaseDBModel):
    """
    Organization model for multi-tenant support
    组织/企业表
    """

    __tablename__ = "organization"

    name: Mapped[str] = mapped_column(String(100), nullable=False, comment="组织名称")
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, comment="组织编码")
    description: Mapped[str] = mapped_column(Text, nullable=True, comment="组织描述")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, comment="是否启用")

    # Parent organization for hierarchical structure
    parent_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("organization.id"),
        nullable=True,
        comment="父组织ID"
    )

    # Relationships
    users: Mapped[List["User"]] = relationship(
        "User",
        back_populates="organization",
        lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<Organization(id={self.id}, name={self.name})>"


class User(BaseDBModel):
    """
    User model
    用户表
    """

    __tablename__ = "user"

    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True,
        nullable=False,
        comment="用户名"
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
        comment="邮箱"
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="密码哈希"
    )

    full_name: Mapped[str] = mapped_column(String(100), nullable=True, comment="全名")
    phone: Mapped[str] = mapped_column(String(20), nullable=True, comment="手机号")

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="是否激活"
    )

    is_superuser: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
        comment="是否超级管理员"
    )

    # Organization relationship (multi-tenant)
    org_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("organization.id"),
        nullable=False,
        index=True,
        comment="所属组织ID"
    )

    organization: Mapped[Organization] = relationship(
        "Organization",
        back_populates="users",
        lazy="selectin"
    )

    # Roles relationship (many-to-many)
    roles: Mapped[List["Role"]] = relationship(
        "Role",
        secondary=user_roles,
        back_populates="users",
        lazy="selectin"
    )

    # Last login tracking
    last_login: Mapped[datetime] = mapped_column(
        nullable=True,
        comment="最后登录时间"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username}, org_id={self.org_id})>"

    def has_permission(self, permission_code: str) -> bool:
        """
        Check if user has a specific permission

        Args:
            permission_code: Permission code to check

        Returns:
            True if user has the permission, False otherwise
        """
        if self.is_superuser:
            return True

        for role in self.roles:
            for perm in role.permissions:
                if perm.code == permission_code:
                    return True

        return False

    def has_role(self, role_code: str) -> bool:
        """
        Check if user has a specific role

        Args:
            role_code: Role code to check

        Returns:
            True if user has the role, False otherwise
        """
        if self.is_superuser:
            return True

        return any(role.code == role_code for role in self.roles)


class Role(BaseDBModel):
    """
    Role model for RBAC
    角色表
    """

    __tablename__ = "role"

    name: Mapped[str] = mapped_column(String(50), nullable=False, comment="角色名称")
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, comment="角色编码")
    description: Mapped[str] = mapped_column(Text, nullable=True, comment="角色描述")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, comment="是否启用")

    # Relationships
    users: Mapped[List[User]] = relationship(
        "User",
        secondary=user_roles,
        back_populates="roles",
        lazy="selectin"
    )

    permissions: Mapped[List["Permission"]] = relationship(
        "Permission",
        secondary=role_permissions,
        back_populates="roles",
        lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<Role(id={self.id}, code={self.code})>"


class Permission(BaseDBModel):
    """
    Permission model for RBAC
    权限表
    """

    __tablename__ = "permission"

    name: Mapped[str] = mapped_column(String(50), nullable=False, comment="权限名称")
    code: Mapped[str] = mapped_column(String(100), unique=True, index=True, comment="权限编码")
    description: Mapped[str] = mapped_column(Text, nullable=True, comment="权限描述")

    # Permission category (e.g., "user", "report", "meeting")
    category: Mapped[str] = mapped_column(String(50), nullable=True, comment="权限分类")

    # Relationships
    roles: Mapped[List[Role]] = relationship(
        "Role",
        secondary=role_permissions,
        back_populates="permissions",
        lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<Permission(id={self.id}, code={self.code})>"
