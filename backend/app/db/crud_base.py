"""
Base CRUD operations
通用 CRUD 基类，支持软删除、多租户隔离
"""
from typing import Generic, TypeVar, Type, Optional, Any, Sequence
from sqlalchemy import select, update, delete, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import Select

from app.db.base import BaseDBModel, TenantBaseModel
from app.core.logging import get_logger
from app.core.exceptions import NotFoundException

ModelType = TypeVar("ModelType", bound=BaseDBModel)

logger = get_logger(__name__)


class CRUDBase(Generic[ModelType]):
    """
    Base CRUD class with common database operations

    Features:
    - Automatic soft delete support (is_deleted filter)
    - Pagination support
    - Create, Read, Update, Delete operations
    - Bulk operations

    Usage:
        class UserRepository(CRUDBase[User]):
            pass

        user_repo = UserRepository(User)

        # Create
        user = await user_repo.create(db, obj_in=user_data, current_user="admin", current_user_id=1)

        # Get by ID
        user = await user_repo.get(db, id=1)

        # Get all with pagination
        users = await user_repo.get_multi(db, page=1, page_size=20)

        # Update
        user = await user_repo.update(db, id=1, obj_in={"name": "New Name"}, current_user="admin", current_user_id=1)

        # Soft delete
        await user_repo.soft_delete(db, id=1, current_user="admin", current_user_id=1)
    """

    def __init__(self, model: Type[ModelType]):
        """
        Initialize CRUD object with a SQLAlchemy model

        Args:
            model: SQLAlchemy model class
        """
        self.model = model

    def _apply_soft_delete_filter(self, query: Select) -> Select:
        """Apply soft delete filter (is_deleted = 0)"""
        return query.where(self.model.is_deleted == 0)

    async def get(
        self,
        db: AsyncSession,
        id: int,
        include_deleted: bool = False,
    ) -> Optional[ModelType]:
        """
        Get a single record by ID

        Args:
            db: Database session
            id: Record ID
            include_deleted: Whether to include soft-deleted records

        Returns:
            Model instance or None
        """
        query = select(self.model).where(self.model.id == id)

        if not include_deleted:
            query = self._apply_soft_delete_filter(query)

        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_field(
        self,
        db: AsyncSession,
        field_name: str,
        value: Any,
        include_deleted: bool = False,
    ) -> Optional[ModelType]:
        """
        Get a single record by field value

        Args:
            db: Database session
            field_name: Field name to filter by
            value: Field value
            include_deleted: Whether to include soft-deleted records

        Returns:
            Model instance or None
        """
        query = select(self.model).where(getattr(self.model, field_name) == value)

        if not include_deleted:
            query = self._apply_soft_delete_filter(query)

        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_multi(
        self,
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        include_deleted: bool = False,
    ) -> Sequence[ModelType]:
        """
        Get multiple records with pagination

        Args:
            db: Database session
            page: Page number (1-based)
            page_size: Number of items per page
            include_deleted: Whether to include soft-deleted records

        Returns:
            List of model instances
        """
        query = select(self.model)

        if not include_deleted:
            query = self._apply_soft_delete_filter(query)

        # Add pagination
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)

        result = await db.execute(query)
        return result.scalars().all()

    async def count(
        self,
        db: AsyncSession,
        include_deleted: bool = False,
    ) -> int:
        """
        Count total number of records

        Args:
            db: Database session
            include_deleted: Whether to include soft-deleted records

        Returns:
            Total count
        """
        query = select(func.count(self.model.id))

        if not include_deleted:
            query = query.where(self.model.is_deleted == 0)

        result = await db.execute(query)
        return result.scalar_one()

    async def create(
        self,
        db: AsyncSession,
        obj_in: dict,
        current_user: str,
        current_user_id: int,
    ) -> ModelType:
        """
        Create a new record

        Args:
            db: Database session
            obj_in: Dictionary of field values
            current_user: Current user name
            current_user_id: Current user ID

        Returns:
            Created model instance
        """
        # Add audit fields
        obj_in["create_user"] = current_user
        obj_in["create_user_id"] = current_user_id

        # Create instance
        db_obj = self.model(**obj_in)
        db.add(db_obj)
        await db.flush()
        await db.refresh(db_obj)

        logger.info(f"Created {self.model.__name__} id={db_obj.id} by user_id={current_user_id}")

        return db_obj

    async def update(
        self,
        db: AsyncSession,
        id: int,
        obj_in: dict,
        current_user: str,
        current_user_id: int,
    ) -> Optional[ModelType]:
        """
        Update a record

        Args:
            db: Database session
            id: Record ID
            obj_in: Dictionary of field values to update
            current_user: Current user name
            current_user_id: Current user ID

        Returns:
            Updated model instance or None if not found
        """
        # Get existing record
        db_obj = await self.get(db, id=id)
        if not db_obj:
            return None

        # Add audit fields
        obj_in["update_user"] = current_user
        obj_in["update_user_id"] = current_user_id

        # Update fields
        for field, value in obj_in.items():
            setattr(db_obj, field, value)

        await db.flush()
        await db.refresh(db_obj)

        logger.info(f"Updated {self.model.__name__} id={id} by user_id={current_user_id}")

        return db_obj

    async def soft_delete(
        self,
        db: AsyncSession,
        id: int,
        current_user: str,
        current_user_id: int,
    ) -> bool:
        """
        Soft delete a record (set is_deleted = 1)

        Args:
            db: Database session
            id: Record ID
            current_user: Current user name
            current_user_id: Current user ID

        Returns:
            True if deleted, False if not found
        """
        db_obj = await self.get(db, id=id)
        if not db_obj:
            return False

        db_obj.is_deleted = 1
        db_obj.update_user = current_user
        db_obj.update_user_id = current_user_id

        await db.flush()

        logger.info(f"Soft deleted {self.model.__name__} id={id} by user_id={current_user_id}")

        return True

    async def hard_delete(
        self,
        db: AsyncSession,
        id: int,
    ) -> bool:
        """
        Hard delete a record (permanently remove from database)

        ⚠️  Use with caution! This cannot be undone.

        Args:
            db: Database session
            id: Record ID

        Returns:
            True if deleted, False if not found
        """
        query = delete(self.model).where(self.model.id == id)
        result = await db.execute(query)

        logger.warning(f"Hard deleted {self.model.__name__} id={id}")

        return result.rowcount > 0


class TenantCRUDBase(CRUDBase[ModelType]):
    """
    CRUD base with multi-tenant support

    Automatically filters queries by org_id

    Usage:
        class HealthRecordRepository(TenantCRUDBase[HealthRecord]):
            pass

        health_repo = HealthRecordRepository(HealthRecord)

        # All queries automatically filtered by org_id
        record = await health_repo.get(db, id=1, org_id=10)
        records = await health_repo.get_multi(db, org_id=10, page=1, page_size=20)
    """

    def _apply_tenant_filter(self, query: Select, org_id: int) -> Select:
        """Apply tenant filter (org_id)"""
        return query.where(self.model.org_id == org_id)

    async def get(
        self,
        db: AsyncSession,
        id: int,
        org_id: int,
        include_deleted: bool = False,
    ) -> Optional[ModelType]:
        """Get by ID with org_id filter"""
        query = select(self.model).where(self.model.id == id)
        query = self._apply_tenant_filter(query, org_id)

        if not include_deleted:
            query = self._apply_soft_delete_filter(query)

        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_multi(
        self,
        db: AsyncSession,
        org_id: int,
        page: int = 1,
        page_size: int = 20,
        include_deleted: bool = False,
    ) -> Sequence[ModelType]:
        """Get multiple records with org_id filter"""
        query = select(self.model)
        query = self._apply_tenant_filter(query, org_id)

        if not include_deleted:
            query = self._apply_soft_delete_filter(query)

        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)

        result = await db.execute(query)
        return result.scalars().all()

    async def count(
        self,
        db: AsyncSession,
        org_id: int,
        include_deleted: bool = False,
    ) -> int:
        """Count records with org_id filter"""
        query = select(func.count(self.model.id))
        query = self._apply_tenant_filter(query, org_id)

        if not include_deleted:
            query = query.where(self.model.is_deleted == 0)

        result = await db.execute(query)
        return result.scalar_one()

    async def create(
        self,
        db: AsyncSession,
        obj_in: dict,
        org_id: int,
        current_user: str,
        current_user_id: int,
    ) -> ModelType:
        """Create with org_id"""
        obj_in["org_id"] = org_id
        return await super().create(db, obj_in, current_user, current_user_id)
