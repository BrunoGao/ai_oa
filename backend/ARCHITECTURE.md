# FastAPI 企业级脚手架架构文档

## 📋 概述

这是一套专为 **B 端数据平台 + AI 调用 + 城市/物业/健康业务** 设计的 FastAPI 脚手架。

### 核心定位

适配场景：
- 城市服务平台 / 物业管理 / 健康管理 / 股票推荐等 B 端项目
- 强依赖：PostgreSQL / MySQL、Redis、消息队列、LLM 调用、对接前端（React/Vue）
- 部署方式：Docker / K8s、分环境（dev / stage / prod）、CI/CD

### 核心特性

✅ **8 大核心功能模块**：

1. **配置 & 环境管理** - 统一配置管理
2. **日志 & 统一返回 & 错误处理** - 结构化日志、统一响应格式
3. **DB & ORM & 通用字段** - 审计字段、软删除、多租户
4. **用户认证 / 鉴权 / 多租户** - JWT + RBAC + 组织隔离
5. **通用业务基建** - 分页、查询过滤、审计日志
6. **异步任务 & 定时任务** - ASR、LLM 调用、批处理（可选）
7. **外部服务封装** - LLM、HTTP、消息通知
8. **运维可观测** - 健康检查、metrics、请求链路 ID

---

## 📁 项目结构

```
ljwx-fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py                     # FastAPI 主入口
│   │
│   ├── core/                       # ⭐️ 核心模块
│   │   ├── config.py              # 配置管理 (pydantic-settings)
│   │   ├── database.py            # 数据库连接（旧版，兼容）
│   │   ├── redis.py               # Redis 客户端
│   │   ├── logging.py             # ⭐️ 结构化日志 (loguru + context)
│   │   ├── response.py            # ⭐️ 统一返回格式 (ApiResponse)
│   │   ├── exceptions.py          # ⭐️ 自定义异常 + 全局处理器
│   │   ├── middleware.py          # ⭐️ 请求追踪、日志、性能监控
│   │   └── security.py            # ⭐️ JWT、密码加密
│   │
│   ├── db/                         # ⭐️ 数据库层
│   │   ├── __init__.py
│   │   ├── base.py                # ⭐️ BaseDBModel (审计字段 + 软删除)
│   │   ├── session.py             # 异步 Session 管理
│   │   └── crud_base.py           # ⭐️ 通用 CRUD + 多租户支持
│   │
│   ├── models/                     # 📊 数据库模型
│   │   ├── __init__.py
│   │   ├── user.py                # ⭐️ User、Role、Permission、Organization
│   │   ├── audit.py               # ⭐️ 审计日志模型
│   │   └── meeting.py             # 📝 示例：会议纪要模型
│   │
│   ├── schemas/                    # 📦 Pydantic 模型
│   │   ├── __init__.py
│   │   └── auth.py                # ⭐️ 认证相关 schemas
│   │
│   ├── api/                        # 🌐 API 路由
│   │   ├── __init__.py
│   │   ├── deps.py                # ⭐️ 依赖注入 (get_current_user, require_permission)
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── endpoints/
│   │           ├── health.py      # 健康检查
│   │           └── auth.py        # ⭐️ 认证接口 (登录、注册、刷新token)
│   │
│   ├── services/                   # 💼 业务逻辑层
│   │   ├── __init__.py
│   │   └── audit.py               # ⭐️ 审计日志服务
│   │
│   ├── clients/                    # 🔌 外部服务客户端
│   │   ├── __init__.py
│   │   ├── http.py                # ⭐️ HTTP 客户端 (重试 + 超时 + trace_id)
│   │   └── llm.py                 # ⭐️ LLM 客户端 (OpenAI/Ollama/DeepSeek)
│   │
│   └── utils/                      # 🛠️ 工具函数
│       └── __init__.py
│
├── tests/                          # 🧪 测试
│   ├── __init__.py
│   └── test_api.py
│
├── static/                         # 静态文件
├── templates/                      # HTML 模板
├── logs/                           # 日志文件目录
│
├── .env                           # 环境变量配置
├── .env.example                   # 环境变量示例
├── requirements.txt               # Python 依赖
├── alembic.ini                    # Alembic 配置
├── Dockerfile                     # Docker 镜像
├── docker-compose.yml             # Docker Compose
└── README.md                      # 项目说明
```

---

## 🎯 核心功能详解

### 1. 配置 & 环境管理

**文件**: `app/core/config.py`

使用 `pydantic-settings` 统一管理配置：

```python
from app.core.config import settings

# 使用配置
database_url = settings.database_url
log_level = settings.log_level
```

**关键配置项**：
- APP_NAME, APP_VERSION, DEBUG, ENVIRONMENT
- DATABASE_* (PostgreSQL 连接)
- REDIS_* (Redis 连接)
- JWT_SECRET, ACCESS_TOKEN_EXPIRE_MINUTES
- LOG_LEVEL, LOG_FILE
- ALLOWED_ORIGINS (CORS)

---

### 2. 日志系统

**文件**: `app/core/logging.py`

**特性**：
- ✅ 结构化日志 (使用 loguru)
- ✅ 自动注入 request_id、user_id、org_id
- ✅ 区分 access log 和 app log
- ✅ 日志轮转 (10MB / 30天保留)

**使用方式**：

```python
from app.core.logging import get_logger

logger = get_logger(__name__)

logger.info("用户登录成功")
logger.error("数据库连接失败", exc_info=True)
```

**自动上下文**：
- 每个请求自动生成 `request_id`
- 认证用户自动记录 `user_id` 和 `org_id`

---

### 3. 统一返回格式

**文件**: `app/core/response.py`

**标准格式**：

```json
{
  "code": 0,
  "message": "ok",
  "data": {...},
  "trace_id": "uuid"
}
```

**使用方式**：

```python
from app.core.response import success, error, paginated_success

# 成功响应
return success(data={"user": user_data})

# 错误响应
return error(message="用户不存在", code=404)

# 分页响应
return paginated_success(
    items=users,
    total=100,
    page=1,
    page_size=20
)
```

---

### 4. 异常处理

**文件**: `app/core/exceptions.py`

**内置异常类**：
- `NotFoundException` (404)
- `BadRequestException` (400)
- `UnauthorizedException` (401)
- `ForbiddenException` (403)
- `ValidationException` (422)
- `DatabaseException` (500)
- `ExternalServiceException` (502)

**使用方式**：

```python
from app.core.exceptions import NotFoundException

if not user:
    raise NotFoundException("用户不存在")
```

**自动处理**：
- 所有异常自动转换为统一格式
- 自动记录 trace_id
- 生产环境隐藏内部错误详情

---

### 5. BaseModel 和审计字段

**文件**: `app/db/base.py`

**所有表自动包含以下字段**：

```python
class BaseDBModel(Base):
    id: int                     # 主键
    create_user: str            # 创建人用户名
    create_user_id: int         # 创建人用户ID
    create_time: datetime       # 创建时间
    update_user: str            # 更新人用户名
    update_user_id: int         # 更新人用户ID
    update_time: datetime       # 更新时间
    is_deleted: int             # 软删除标记 (0=未删除, 1=已删除)
```

**多租户模型**：

```python
class TenantBaseModel(BaseDBModel):
    org_id: int                 # 组织ID（多租户隔离）
```

**使用示例**：

```python
from app.db.base import TenantBaseModel

class HealthRecord(TenantBaseModel):
    __tablename__ = "health_record"

    user_id: Mapped[int] = mapped_column(BigInteger)
    blood_pressure: Mapped[str] = mapped_column(String(20))
```

---

### 6. 通用 CRUD

**文件**: `app/db/crud_base.py`

**特性**：
- ✅ 自动软删除过滤 (`is_deleted = 0`)
- ✅ 分页支持
- ✅ 多租户自动隔离 (`org_id` 过滤)
- ✅ 审计字段自动填充

**使用方式**：

```python
from app.db.crud_base import TenantCRUDBase
from app.models.meeting import Meeting

class MeetingRepository(TenantCRUDBase[Meeting]):
    pass

meeting_repo = MeetingRepository(Meeting)

# 创建
meeting = await meeting_repo.create(
    db=db,
    obj_in={"title": "产品评审会议"},
    org_id=current_user.org_id,
    current_user=current_user.username,
    current_user_id=current_user.id,
)

# 查询（自动过滤 org_id 和 is_deleted）
meetings = await meeting_repo.get_multi(
    db=db,
    org_id=current_user.org_id,
    page=1,
    page_size=20,
)

# 软删除
await meeting_repo.soft_delete(
    db=db,
    id=meeting_id,
    org_id=current_user.org_id,
    current_user=current_user.username,
    current_user_id=current_user.id,
)
```

---

### 7. 认证 & 鉴权

**相关文件**：
- `app/core/security.py` - JWT 工具
- `app/models/user.py` - User、Role、Permission、Organization
- `app/api/deps.py` - 认证依赖
- `app/api/v1/endpoints/auth.py` - 认证接口

**RBAC 数据模型**：

```
Organization (组织/企业)
    ↓
User (用户)
    ↓ many-to-many
Role (角色)
    ↓ many-to-many
Permission (权限)
```

**使用示例**：

```python
from app.api.deps import CurrentUser, require_permission, require_role

# 获取当前用户
@router.get("/me")
async def get_me(current_user: CurrentUser):
    return success(data={"username": current_user.username})

# 需要特定权限
@router.post("/users")
async def create_user(
    current_user: User = Depends(require_permission("user:create"))
):
    # 只有拥有 "user:create" 权限的用户才能访问
    pass

# 需要特定角色
@router.get("/admin/dashboard")
async def admin_dashboard(
    current_user: User = Depends(require_role("admin"))
):
    # 只有 admin 角色才能访问
    pass
```

**认证流程**：

1. 用户登录 → 返回 `access_token` 和 `refresh_token`
2. 请求时在 Header 中携带：`Authorization: Bearer {access_token}`
3. 中间件自动解析 token，注入 `current_user`
4. 权限检查依赖自动验证角色和权限

---

### 8. 审计日志

**文件**:
- `app/models/audit.py` - 审计日志模型
- `app/services/audit.py` - 审计日志服务

**记录内容**：
- 谁 (user_id, username)
- 在哪个组织 (org_id)
- 什么时间 (create_time)
- 做了什么 (action: create/update/delete/login/export...)
- 操作的资源 (module, resource_type, resource_id)
- 数据变化 (before_data, after_data)
- IP 和 User Agent

**使用示例**：

```python
from app.services.audit import create_audit_log_from_request, AuditAction

@router.post("/users")
async def create_user(
    request: Request,
    user_data: UserCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    # 创建用户
    new_user = await user_repo.create(...)

    # 记录审计日志
    await create_audit_log_from_request(
        db=db,
        request=request,
        user_id=current_user.id,
        username=current_user.username,
        org_id=current_user.org_id,
        action=AuditAction.CREATE,
        module="user",
        resource_type="User",
        resource_id=new_user.id,
        after_data=new_user.to_dict(),
        description="创建新用户",
    )

    return success(data=new_user)
```

---

### 9. 外部服务封装

#### 9.1 HTTP 客户端

**文件**: `app/clients/http.py`

**特性**：
- ✅ 自动重试 (指数退避)
- ✅ 超时控制
- ✅ trace_id 透传
- ✅ 统一错误处理

**使用示例**：

```python
from app.clients.http import http_client

# GET 请求
response = await http_client.get("https://api.example.com/users")
data = response.json()

# POST 请求
response = await http_client.post(
    "https://api.example.com/users",
    json={"name": "Zhang San"},
)
```

#### 9.2 LLM 客户端

**文件**: `app/clients/llm.py`

**支持的提供商**：
- OpenAI
- OpenRouter
- Ollama (本地)
- DeepSeek
- Qwen (通义千问)

**使用示例**：

```python
from app.clients.llm import create_llm_client, LLMProvider

# OpenAI
client = create_llm_client(
    provider=LLMProvider.OPENAI,
    api_key="sk-...",
)

# Ollama (本地)
client = create_llm_client(
    provider=LLMProvider.OLLAMA,
    base_url="http://localhost:11434",
    model="llama2",
)

# 调用
response = await client.chat(
    messages=[
        {"role": "system", "content": "你是一个会议纪要助手"},
        {"role": "user", "content": "请总结这段会议内容：..."}
    ],
    model="gpt-3.5-turbo",
    temperature=0.7,
)

print(response)  # 生成的摘要文本
```

---

### 10. 中间件

**文件**: `app/core/middleware.py`

**RequestTrackingMiddleware**：
- 生成/提取 request_id
- 设置请求上下文 (日志自动注入)
- 记录请求耗时
- 添加响应头 (X-Request-ID, X-Process-Time)

**SecurityHeadersMiddleware**：
- 添加安全响应头
- X-Content-Type-Options, X-Frame-Options, X-XSS-Protection

---

## 🚀 快速开始

### 1. 安装依赖

```bash
cd ljwx-fastapi
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 配置数据库和 Redis
```

### 3. 初始化数据库

```bash
# 使用 Alembic 创建迁移
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### 4. 启动应用

```bash
python run.py
```

访问：
- API 文档: http://localhost:5115/docs
- Dashboard: http://localhost:5115

---

## 📝 示例：创建新业务模块

### 步骤 1：创建数据模型

```python
# app/models/health_record.py
from app.db.base import TenantBaseModel

class HealthRecord(TenantBaseModel):
    __tablename__ = "health_record"

    user_id: Mapped[int] = mapped_column(BigInteger)
    blood_pressure: Mapped[str] = mapped_column(String(20))
    heart_rate: Mapped[int] = mapped_column(Integer)
```

### 步骤 2：创建 Repository

```python
# app/services/health.py
from app.db.crud_base import TenantCRUDBase
from app.models.health_record import HealthRecord

class HealthRecordRepository(TenantCRUDBase[HealthRecord]):
    pass

health_repo = HealthRecordRepository(HealthRecord)
```

### 步骤 3：创建 Schemas

```python
# app/schemas/health.py
from pydantic import BaseModel

class HealthRecordCreate(BaseModel):
    blood_pressure: str
    heart_rate: int
```

### 步骤 4：创建 API

```python
# app/api/v1/endpoints/health_records.py
from fastapi import APIRouter, Depends
from app.api.deps import CurrentUser
from app.db.session import get_db
from app.core.response import success, paginated_success

router = APIRouter()

@router.post("/")
async def create_health_record(
    data: HealthRecordCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    record = await health_repo.create(
        db=db,
        obj_in=data.model_dump(),
        org_id=current_user.org_id,
        current_user=current_user.username,
        current_user_id=current_user.id,
    )
    return success(data=record.to_dict())

@router.get("/")
async def list_health_records(
    current_user: CurrentUser,
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    records = await health_repo.get_multi(
        db=db,
        org_id=current_user.org_id,
        page=page,
        page_size=page_size,
    )
    total = await health_repo.count(db=db, org_id=current_user.org_id)

    return paginated_success(
        items=[r.to_dict() for r in records],
        total=total,
        page=page,
        page_size=page_size,
    )
```

### 步骤 5：注册路由

```python
# app/api/v1/__init__.py
from app.api.v1.endpoints import health_records

api_router.include_router(
    health_records.router,
    prefix="/health-records",
    tags=["Health Records"]
)
```

---

## 🎯 最佳实践

### 1. 数据库操作

- ✅ 使用 Repository 模式
- ✅ 所有表继承 `BaseDBModel` 或 `TenantBaseModel`
- ✅ 使用软删除，不要硬删除
- ✅ 创建/更新时自动填充审计字段

### 2. 认证鉴权

- ✅ 敏感操作使用 `require_permission`
- ✅ 管理功能使用 `require_role`
- ✅ Token 有效期设置合理（默认 30 分钟）
- ✅ 生产环境使用强密钥 (`SECRET_KEY`)

### 3. 日志记录

- ✅ 使用结构化日志 (`logger.info/error`)
- ✅ 关键操作记录审计日志
- ✅ 错误信息包含上下文 (user_id, org_id)

### 4. 错误处理

- ✅ 使用自定义异常类
- ✅ 不要暴露内部错误给用户
- ✅ 记录 trace_id 方便排查

### 5. 性能优化

- ✅ 使用分页查询，避免全量加载
- ✅ 使用 Redis 缓存热点数据
- ✅ 数据库连接池配置合理
- ✅ 慢查询监控和优化

---

## 🔧 运维建议

### 生产环境配置

```bash
# .env (生产环境)
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=INFO

# 使用强密钥
SECRET_KEY=your-very-strong-random-secret-key

# 限制 CORS
ALLOWED_ORIGINS=https://yourdomain.com

# 数据库连接池
DATABASE_POOL_SIZE=20
DATABASE_MAX_OVERFLOW=40
```

### Docker 部署

```bash
docker-compose up -d
```

### 健康检查

- `/api/v1/health/` - 基础检查
- `/api/v1/health/db` - 数据库检查
- `/api/v1/health/redis` - Redis 检查
- `/api/v1/health/full` - 完整检查

---

## 📚 技术栈

- **FastAPI** >=0.115.0 - Web 框架
- **SQLAlchemy** >=2.0.36 - ORM
- **psycopg** >=3.2.0 - PostgreSQL 异步驱动
- **Redis** >=5.2.0 - 缓存
- **loguru** >=0.7.3 - 日志
- **python-jose** - JWT
- **passlib** - 密码加密
- **httpx** - HTTP 客户端
- **tenacity** - 重试机制

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License
