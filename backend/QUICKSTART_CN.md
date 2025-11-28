# 🚀 FastAPI 脚手架快速开始

## 这个脚手架能做什么？

这是一套专为 **B 端业务** 设计的企业级 FastAPI 脚手架，开箱即用：

✅ **多租户系统** - 支持组织隔离
✅ **完整的用户认证鉴权** - JWT + RBAC
✅ **审计日志** - 记录所有关键操作
✅ **软删除** - 数据安全不丢失
✅ **结构化日志** - 自动记录 request_id、user_id
✅ **LLM 集成** - 支持 OpenAI/Ollama/DeepSeek 等
✅ **统一错误处理** - 优雅的错误提示
✅ **分页查询** - 内置分页支持

**适合场景**：
- 城市服务平台 / 物业管理系统
- 健康管理 / 智慧园区
- AI 会议纪要 / 智能客服
- 数据分析平台 / 报表系统

---

## 📦 5分钟部署

### 方式一：本地开发（推荐）

```bash
# 1. 进入项目目录
cd ljwx-fastapi

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
cp .env.example .env
# 编辑 .env，配置数据库和 Redis（默认配置即可本地运行）

# 5. 启动应用
python run.py
```

访问：
- **API 文档**: http://localhost:5115/docs
- **Dashboard**: http://localhost:5115

### 方式二：Docker 部署

```bash
# 一键启动（包含 PostgreSQL + Redis + FastAPI）
docker-compose up -d

# 查看日志
docker-compose logs -f app
```

---

## 🎯 第一个 API：用户注册和登录

### 1. 初始化数据库

首先需要创建组织和用户表：

```bash
# 运行数据库迁移
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

或者直接使用 Python 初始化：

```python
# 创建初始数据脚本 scripts/init_db.py
from sqlalchemy import select
from app.db.session import AsyncSessionLocal
from app.models.user import Organization, User, Role
from app.core.security import get_password_hash
import asyncio

async def init_db():
    async with AsyncSessionLocal() as db:
        # 创建默认组织
        org = Organization(
            name="默认组织",
            code="ORG001",
            description="系统默认组织",
            create_user="system",
            create_user_id=0,
        )
        db.add(org)
        await db.commit()
        await db.refresh(org)

        # 创建管理员用户
        admin = User(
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
        db.add(admin)
        await db.commit()

        print("✅ 数据库初始化完成")
        print(f"   组织: {org.name} (ID: {org.id})")
        print(f"   管理员: {admin.username} / admin123")

if __name__ == "__main__":
    asyncio.run(init_db())
```

运行初始化：

```bash
python scripts/init_db.py
```

### 2. 测试登录 API

```bash
curl -X POST "http://localhost:5115/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

**返回示例**：

```json
{
  "code": 0,
  "message": "登录成功",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "expires_in": 1800,
    "user": {
      "id": 1,
      "username": "admin",
      "email": "admin@example.com",
      "org_id": 1,
      "roles": ["admin"],
      "is_superuser": true
    }
  },
  "trace_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### 3. 使用 Token 访问受保护的接口

```bash
# 获取当前用户信息
curl -X GET "http://localhost:5115/api/v1/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 📝 创建你的第一个业务模块

### 场景：健康记录管理

#### 1. 创建数据模型

```python
# app/models/health_record.py
from sqlalchemy import String, BigInteger, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import TenantBaseModel

class HealthRecord(TenantBaseModel):
    """健康记录 - 自动包含审计字段、软删除、多租户"""

    __tablename__ = "health_record"

    user_id: Mapped[int] = mapped_column(BigInteger, comment="用户ID")
    blood_pressure: Mapped[str] = mapped_column(String(20), comment="血压")
    heart_rate: Mapped[int] = mapped_column(Integer, comment="心率")
    temperature: Mapped[float] = mapped_column(Float, comment="体温")
```

#### 2. 创建 Pydantic Schemas

```python
# app/schemas/health.py
from pydantic import BaseModel

class HealthRecordCreate(BaseModel):
    user_id: int
    blood_pressure: str
    heart_rate: int
    temperature: float

class HealthRecordResponse(BaseModel):
    id: int
    user_id: int
    blood_pressure: str
    heart_rate: int
    temperature: float
    org_id: int
    create_time: str

    class Config:
        from_attributes = True
```

#### 3. 创建 Repository

```python
# app/services/health.py
from app.db.crud_base import TenantCRUDBase
from app.models.health_record import HealthRecord

class HealthRecordRepository(TenantCRUDBase[HealthRecord]):
    pass

health_repo = HealthRecordRepository(HealthRecord)
```

#### 4. 创建 API 接口

```python
# app/api/v1/endpoints/health_records.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.api.deps import CurrentUser
from app.core.response import success, paginated_success
from app.schemas.health import HealthRecordCreate, HealthRecordResponse
from app.services.health import health_repo

router = APIRouter()


@router.post("/", response_model=dict)
async def create_health_record(
    data: HealthRecordCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    """创建健康记录"""
    record = await health_repo.create(
        db=db,
        obj_in=data.model_dump(),
        org_id=current_user.org_id,
        current_user=current_user.username,
        current_user_id=current_user.id,
    )

    return success(data=record.to_dict(), message="创建成功")


@router.get("/", response_model=dict)
async def list_health_records(
    current_user: CurrentUser,
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """获取健康记录列表（自动按 org_id 过滤）"""
    records = await health_repo.get_multi(
        db=db,
        org_id=current_user.org_id,
        page=page,
        page_size=page_size,
    )

    total = await health_repo.count(
        db=db,
        org_id=current_user.org_id,
    )

    return paginated_success(
        items=[r.to_dict() for r in records],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{record_id}", response_model=dict)
async def get_health_record(
    record_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    """获取单条健康记录"""
    record = await health_repo.get(
        db=db,
        id=record_id,
        org_id=current_user.org_id,
    )

    if not record:
        from app.core.exceptions import NotFoundException
        raise NotFoundException("健康记录不存在")

    return success(data=record.to_dict())


@router.put("/{record_id}", response_model=dict)
async def update_health_record(
    record_id: int,
    data: HealthRecordCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    """更新健康记录"""
    record = await health_repo.update(
        db=db,
        id=record_id,
        obj_in=data.model_dump(),
        current_user=current_user.username,
        current_user_id=current_user.id,
    )

    if not record:
        from app.core.exceptions import NotFoundException
        raise NotFoundException("健康记录不存在")

    return success(data=record.to_dict(), message="更新成功")


@router.delete("/{record_id}", response_model=dict)
async def delete_health_record(
    record_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    """软删除健康记录"""
    success_flag = await health_repo.soft_delete(
        db=db,
        id=record_id,
        current_user=current_user.username,
        current_user_id=current_user.id,
    )

    if not success_flag:
        from app.core.exceptions import NotFoundException
        raise NotFoundException("健康记录不存在")

    return success(message="删除成功")
```

#### 5. 注册路由

```python
# app/api/v1/__init__.py
from app.api.v1.endpoints import health, auth, health_records

api_router.include_router(health.router, prefix="/health", tags=["Health Check"])
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(
    health_records.router,
    prefix="/health-records",
    tags=["Health Records"]
)
```

#### 6. 运行迁移

```bash
# 生成迁移文件
alembic revision --autogenerate -m "Add health_record table"

# 应用迁移
alembic upgrade head
```

#### 7. 测试 API

```bash
# 创建健康记录
curl -X POST "http://localhost:5115/api/v1/health-records/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "blood_pressure": "120/80",
    "heart_rate": 75,
    "temperature": 36.5
  }'

# 获取列表
curl -X GET "http://localhost:5115/api/v1/health-records/?page=1&page_size=20" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 🎯 常见使用场景

### 1. 调用 LLM 生成摘要

```python
from app.clients.llm import create_llm_client, LLMProvider

# 创建 LLM 客户端
llm_client = create_llm_client(
    provider=LLMProvider.OPENAI,
    api_key="sk-...",
)

# 生成会议摘要
summary = await llm_client.chat(
    messages=[
        {"role": "system", "content": "你是一个会议纪要助手，擅长总结会议内容"},
        {"role": "user", "content": f"请总结以下会议内容：\n{meeting_text}"}
    ],
    model="gpt-3.5-turbo",
    temperature=0.7,
)
```

### 2. 记录审计日志

```python
from app.services.audit import create_audit_log_from_request, AuditAction

await create_audit_log_from_request(
    db=db,
    request=request,
    user_id=current_user.id,
    username=current_user.username,
    org_id=current_user.org_id,
    action=AuditAction.CREATE,
    module="health",
    resource_type="HealthRecord",
    resource_id=record.id,
    after_data=record.to_dict(),
    description="创建健康记录",
)
```

### 3. 权限控制

```python
from app.api.deps import require_permission, require_role

# 需要特定权限
@router.post("/users")
async def create_user(
    current_user: User = Depends(require_permission("user:create"))
):
    # 只有拥有 "user:create" 权限的用户可以访问
    pass

# 需要管理员角色
@router.get("/admin/stats")
async def get_admin_stats(
    current_user: User = Depends(require_role("admin"))
):
    # 只有 admin 角色可以访问
    pass
```

---

## 📚 下一步

- 📖 阅读 [完整架构文档](./ARCHITECTURE.md)
- 🔧 查看 [API 文档](http://localhost:5115/docs)
- 💡 参考示例模块：`app/models/meeting.py`

---

## 🆘 常见问题

### Q: 如何添加新的数据表？

1. 在 `app/models/` 创建模型（继承 `BaseDBModel` 或 `TenantBaseModel`）
2. 运行 `alembic revision --autogenerate -m "描述"`
3. 运行 `alembic upgrade head`

### Q: 如何修改 Token 过期时间？

编辑 `.env` 文件：

```bash
ACCESS_TOKEN_EXPIRE_MINUTES=60  # 改为 60 分钟
```

### Q: 如何配置多个 LLM 提供商？

```python
# 同时使用多个提供商
openai_client = create_llm_client(
    provider=LLMProvider.OPENAI,
    api_key="sk-...",
)

ollama_client = create_llm_client(
    provider=LLMProvider.OLLAMA,
    base_url="http://localhost:11434",
)

# 根据需要选择使用
if use_local:
    response = await ollama_client.chat(...)
else:
    response = await openai_client.chat(...)
```

### Q: 如何实现定时任务？

建议使用 **Celery** 或 **APScheduler**：

```python
# 安装
pip install celery redis

# 配置 Celery（app/tasks/celery_app.py）
from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "tasks",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

# 定义任务
@celery_app.task
def generate_daily_report():
    # 生成日报逻辑
    pass

# 启动 worker
celery -A app.tasks.celery_app worker --loglevel=info
```

---

## 🎉 开始构建你的应用吧！

这个脚手架已经帮你搭好了：

✅ 用户认证鉴权
✅ 多租户数据隔离
✅ 审计日志追踪
✅ LLM 集成
✅ 统一错误处理
✅ 分页查询

你只需要：

1. 定义你的业务模型
2. 创建 API 接口
3. 开始开发业务逻辑

**祝你开发顺利！** 🚀
