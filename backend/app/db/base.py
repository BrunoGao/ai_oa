"""
Base database model with audit fields
所有表都继承的基类，包含通用审计字段
"""
from datetime import datetime
from typing import Optional
from sqlalchemy import String, BigInteger, Integer, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, declared_attr


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models"""
    pass


class BaseDBModel(Base):
    """
    Base model with common audit fields

    所有业务表都应该继承此类，自动包含以下字段：
    - id: 主键
    - create_user: 创建人用户名
    - create_user_id: 创建人用户ID
    - create_time: 创建时间
    - update_user: 更新人用户名
    - update_user_id: 更新人用户ID
    - update_time: 更新时间
    - is_deleted: 软删除标记 (0=未删除, 1=已删除)

    Usage:
        class User(BaseDBModel):
            __tablename__ = "users"

            name: Mapped[str] = mapped_column(String(100))
            email: Mapped[str] = mapped_column(String(255), unique=True)

        # 创建用户时
        user = User(
            name="张三",
            email="zhangsan@example.com",
            create_user="admin",
            create_user_id=1,
        )
    """

    __abstract__ = True

    # Generate table name from class name (convert CamelCase to snake_case)
    @declared_attr.directive
    def __tablename__(cls) -> str:
        """Auto-generate table name from class name"""
        import re
        name = re.sub(r"(?<!^)(?=[A-Z])", "_", cls.__name__).lower()
        return name

    # Primary key
    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        index=True,
        autoincrement=True,
        comment="主键ID"
    )

    # Audit fields - Creator
    create_user: Mapped[str] = mapped_column(
        String(40),
        nullable=False,
        comment="创建人用户名"
    )

    create_user_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        comment="创建人用户ID"
    )

    create_time: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="创建时间"
    )

    # Audit fields - Updater
    update_user: Mapped[Optional[str]] = mapped_column(
        String(40),
        nullable=True,
        comment="更新人用户名"
    )

    update_user_id: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        nullable=True,
        comment="更新人用户ID"
    )

    update_time: Mapped[Optional[datetime]] = mapped_column(
        DateTime,
        nullable=True,
        onupdate=func.now(),
        comment="更新时间"
    )

    # Soft delete flag
    is_deleted: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
        comment="软删除标记 (0=未删除, 1=已删除)"
    )

    def __repr__(self) -> str:
        """String representation"""
        return f"<{self.__class__.__name__}(id={self.id})>"

    def to_dict(self) -> dict:
        """
        Convert model to dictionary

        Returns:
            Dictionary representation of the model
        """
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }


class TenantBaseModel(BaseDBModel):
    """
    Base model with multi-tenant support

    继承自 BaseDBModel，额外增加组织隔离字段：
    - org_id: 组织ID（用于多租户隔离）

    Usage:
        class HealthRecord(TenantBaseModel):
            __tablename__ = "health_records"

            user_id: Mapped[int] = mapped_column(BigInteger)
            blood_pressure: Mapped[str] = mapped_column(String(20))

        # 查询时自动过滤 org_id
        # WHERE org_id = current_org_id AND is_deleted = 0
    """

    __abstract__ = True

    # Organization ID for multi-tenant isolation
    org_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        index=True,
        comment="组织ID（多租户隔离）"
    )

    def __repr__(self) -> str:
        """String representation"""
        return f"<{self.__class__.__name__}(id={self.id}, org_id={self.org_id})>"
