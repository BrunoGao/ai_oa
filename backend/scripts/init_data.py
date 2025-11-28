"""
Initialize database with default data
初始化数据库 - 创建默认组织、管理员用户、角色和权限
"""
import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import select
from app.db.session import AsyncSessionLocal
from app.models.user import Organization, User, Role, Permission
from app.core.security import get_password_hash


async def init_data():
    """Initialize database with default data"""

    print("=" * 50)
    print("Database Data Initialization")
    print("=" * 50)

    async with AsyncSessionLocal() as db:
        try:
            # 1. Create default organization
            print("\n1. Creating default organization...")
            query = select(Organization).where(Organization.code == "ORG001")
            result = await db.execute(query)
            org = result.scalar_one_or_none()

            if not org:
                org = Organization(
                    name="默认组织",
                    code="ORG001",
                    description="系统默认组织",
                    is_active=True,
                    create_user="system",
                    create_user_id=0,
                )
                db.add(org)
                await db.flush()
                await db.refresh(org)
                print(f"   ✅ Created organization: {org.name} (ID: {org.id})")
            else:
                print(f"   ⚠️  Organization already exists: {org.name} (ID: {org.id})")

            # 2. Create default roles
            print("\n2. Creating default roles...")
            roles_data = [
                {
                    "name": "超级管理员",
                    "code": "superadmin",
                    "description": "系统超级管理员，拥有所有权限",
                },
                {
                    "name": "管理员",
                    "code": "admin",
                    "description": "组织管理员，拥有组织内所有权限",
                },
                {
                    "name": "普通用户",
                    "code": "user",
                    "description": "普通用户，拥有基本权限",
                },
            ]

            roles = {}
            for role_data in roles_data:
                query = select(Role).where(Role.code == role_data["code"])
                result = await db.execute(query)
                role = result.scalar_one_or_none()

                if not role:
                    role = Role(
                        name=role_data["name"],
                        code=role_data["code"],
                        description=role_data["description"],
                        is_active=True,
                        create_user="system",
                        create_user_id=0,
                    )
                    db.add(role)
                    await db.flush()
                    await db.refresh(role)
                    print(f"   ✅ Created role: {role.name} ({role.code})")
                else:
                    print(f"   ⚠️  Role already exists: {role.name} ({role.code})")

                roles[role.code] = role

            # 3. Create default permissions
            print("\n3. Creating default permissions...")
            permissions_data = [
                {"name": "查看用户", "code": "user:read", "category": "user"},
                {"name": "创建用户", "code": "user:create", "category": "user"},
                {"name": "更新用户", "code": "user:update", "category": "user"},
                {"name": "删除用户", "code": "user:delete", "category": "user"},
                {"name": "查看角色", "code": "role:read", "category": "role"},
                {"name": "管理角色", "code": "role:manage", "category": "role"},
                {"name": "查看权限", "code": "permission:read", "category": "permission"},
                {"name": "管理权限", "code": "permission:manage", "category": "permission"},
                {"name": "查看组织", "code": "org:read", "category": "organization"},
                {"name": "管理组织", "code": "org:manage", "category": "organization"},
                {"name": "查看审计日志", "code": "audit:read", "category": "audit"},
            ]

            permissions = {}
            for perm_data in permissions_data:
                query = select(Permission).where(Permission.code == perm_data["code"])
                result = await db.execute(query)
                permission = result.scalar_one_or_none()

                if not permission:
                    permission = Permission(
                        name=perm_data["name"],
                        code=perm_data["code"],
                        category=perm_data.get("category"),
                        description=perm_data.get("description"),
                        create_user="system",
                        create_user_id=0,
                    )
                    db.add(permission)
                    await db.flush()
                    await db.refresh(permission)
                    print(f"   ✅ Created permission: {permission.name} ({permission.code})")
                else:
                    print(f"   ⚠️  Permission already exists: {permission.name} ({permission.code})")

                permissions[permission.code] = permission

            # 4. Assign permissions to roles
            print("\n4. Assigning permissions to roles...")

            # Superadmin gets all permissions
            if roles["superadmin"].permissions != list(permissions.values()):
                roles["superadmin"].permissions = list(permissions.values())
                print(f"   ✅ Assigned all permissions to superadmin")

            # Admin gets most permissions except superadmin-specific ones
            admin_permissions = [
                permissions["user:read"],
                permissions["user:create"],
                permissions["user:update"],
                permissions["role:read"],
                permissions["org:read"],
                permissions["audit:read"],
            ]
            if roles["admin"].permissions != admin_permissions:
                roles["admin"].permissions = admin_permissions
                print(f"   ✅ Assigned permissions to admin")

            # User gets basic read permissions
            user_permissions = [
                permissions["user:read"],
                permissions["org:read"],
            ]
            if roles["user"].permissions != user_permissions:
                roles["user"].permissions = user_permissions
                print(f"   ✅ Assigned permissions to user")

            # 5. Create admin user
            print("\n5. Creating admin user...")
            query = select(User).where(User.username == "admin")
            result = await db.execute(query)
            admin_user = result.scalar_one_or_none()

            if not admin_user:
                admin_user = User(
                    username="admin",
                    email="admin@example.com",
                    hashed_password=get_password_hash("admin123"),
                    full_name="系统管理员",
                    org_id=org.id,
                    is_active=True,
                    is_superuser=True,
                    create_user="system",
                    create_user_id=0,
                )
                admin_user.roles = [roles["superadmin"]]
                db.add(admin_user)
                await db.flush()
                await db.refresh(admin_user)
                print(f"   ✅ Created admin user")
                print(f"      Username: admin")
                print(f"      Password: admin123")
                print(f"      Email: admin@example.com")
            else:
                print(f"   ⚠️  Admin user already exists (ID: {admin_user.id})")

            # Commit all changes
            await db.commit()

            print("\n" + "=" * 50)
            print("✅ Database initialization complete!")
            print("=" * 50)
            print("\nDefault credentials:")
            print("  Username: admin")
            print("  Password: admin123")
            print("\nNext steps:")
            print("  1. Run: python run.py")
            print("  2. Visit: http://localhost:5115/docs")
            print("  3. Login with admin credentials")
            print("")

        except Exception as e:
            await db.rollback()
            print(f"\n❌ Error during initialization: {e}")
            import traceback
            traceback.print_exc()
            raise


if __name__ == "__main__":
    asyncio.run(init_data())
