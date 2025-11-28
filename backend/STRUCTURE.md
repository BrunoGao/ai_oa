# 📁 项目结构详解

```
ljwx-fastapi/                           # 项目根目录
│
├── 📄 配置文件
│   ├── .env                           # 环境变量配置（不提交到 Git）
│   ├── .env.example                   # 环境变量示例
│   ├── requirements.txt               # Python 依赖
│   ├── alembic.ini                    # Alembic 数据库迁移配置
│   ├── pytest.ini                     # pytest 配置
│   ├── Dockerfile                     # Docker 镜像配置
│   ├── docker-compose.yml             # Docker Compose 配置
│   └── docker-compose.dev.yml         # 开发环境 Docker 配置
│
├── 📚 文档
│   ├── README.md                      # 项目说明
│   ├── ARCHITECTURE.md                # 架构文档（详细）
│   ├── QUICKSTART_CN.md               # 快速开始指南
│   └── STRUCTURE.md                   # 本文件：目录结构说明
│
├── 🎯 主应用目录 (app/)
│   │
│   ├── main.py                        # ⭐️ FastAPI 主入口
│   │
│   ├── 🔧 core/                       # 核心模块
│   │   ├── config.py                 # ⭐️ 配置管理 (Settings)
│   │   ├── logging.py                # ⭐️ 日志系统 (loguru + context)
│   │   ├── response.py               # ⭐️ 统一返回格式 (success/error/paginated)
│   │   ├── exceptions.py             # ⭐️ 异常定义 + 全局处理器
│   │   ├── middleware.py             # ⭐️ 中间件 (request_id, logging, security)
│   │   ├── security.py               # ⭐️ 安全工具 (JWT, password hash)
│   │   ├── database.py               # 数据库连接（旧版，兼容）
│   │   └── redis.py                  # Redis 客户端
│   │
│   ├── 🗄️ db/                        # 数据库层
│   │   ├── __init__.py
│   │   ├── base.py                   # ⭐️ BaseDBModel + TenantBaseModel
│   │   ├── session.py                # 异步 Session 管理
│   │   └── crud_base.py              # ⭐️ 通用 CRUD (支持软删除 + 多租户)
│   │
│   ├── 📊 models/                    # 数据库模型（SQLAlchemy）
│   │   ├── __init__.py
│   │   ├── user.py                   # ⭐️ User, Role, Permission, Organization
│   │   ├── audit.py                  # ⭐️ AuditLog（审计日志）
│   │   └── meeting.py                # 📝 示例：会议纪要模型
│   │
│   ├── 📦 schemas/                   # Pydantic 数据模型
│   │   ├── __init__.py
│   │   └── auth.py                   # ⭐️ 认证相关 Schemas
│   │
│   ├── 🌐 api/                       # API 路由
│   │   ├── __init__.py
│   │   ├── deps.py                   # ⭐️ 依赖注入
│   │   │                             #    - get_current_user
│   │   │                             #    - require_permission
│   │   │                             #    - require_role
│   │   │
│   │   └── v1/                       # API v1
│   │       ├── __init__.py           # 路由聚合
│   │       └── endpoints/            # 具体端点
│   │           ├── health.py         # 健康检查
│   │           └── auth.py           # ⭐️ 认证接口（登录/注册/刷新token）
│   │
│   ├── 💼 services/                  # 业务逻辑层
│   │   ├── __init__.py
│   │   └── audit.py                  # ⭐️ 审计日志服务
│   │
│   ├── 🔌 clients/                   # 外部服务客户端
│   │   ├── __init__.py
│   │   ├── http.py                   # ⭐️ HTTP 客户端（重试 + 超时 + trace_id）
│   │   └── llm.py                    # ⭐️ LLM 客户端（OpenAI/Ollama/DeepSeek）
│   │
│   └── 🛠️ utils/                     # 工具函数
│       └── __init__.py
│
├── 🧪 tests/                          # 测试
│   ├── __init__.py
│   └── test_api.py
│
├── 📁 其他目录
│   ├── static/                        # 静态文件
│   ├── templates/                     # Jinja2 HTML 模板
│   │   └── dashboard.html
│   ├── logs/                          # 日志文件（运行时生成）
│   │   ├── app.log                   # 应用日志
│   │   └── access.log                # 访问日志
│   └── alembic/                       # Alembic 迁移脚本
│       └── versions/
│
└── 🚀 启动脚本
    ├── run.py                         # Python 启动脚本
    ├── start.sh                       # Shell 启动脚本
    ├── start-docker.sh                # Docker 启动脚本
    └── test_api.sh                    # API 测试脚本
```

---

## 📋 核心文件说明

### ⭐️ 核心模块 (app/core/)

| 文件 | 功能 | 关键特性 |
|------|------|----------|
| `config.py` | 配置管理 | pydantic-settings，自动读取 .env |
| `logging.py` | 日志系统 | loguru，自动注入 request_id/user_id/org_id |
| `response.py` | 统一返回格式 | success/error/paginated_success |
| `exceptions.py` | 异常处理 | 自定义异常 + 全局处理器 |
| `middleware.py` | 中间件 | 请求追踪、日志记录、安全头 |
| `security.py` | 安全工具 | JWT token、密码加密 |

### 🗄️ 数据库层 (app/db/)

| 文件 | 功能 | 关键特性 |
|------|------|----------|
| `base.py` | 基础模型 | BaseDBModel（审计字段）+ TenantBaseModel（多租户） |
| `session.py` | 会话管理 | 异步 Session，自动提交/回滚 |
| `crud_base.py` | 通用 CRUD | 自动软删除过滤、分页、多租户隔离 |

### 📊 数据模型 (app/models/)

| 文件 | 模型 | 说明 |
|------|------|------|
| `user.py` | User, Role, Permission, Organization | 用户认证鉴权 + 多租户 |
| `audit.py` | AuditLog | 审计日志（记录所有关键操作） |
| `meeting.py` | Meeting | 示例：会议纪要业务模型 |

### 🌐 API 路由 (app/api/)

| 文件 | 功能 | 说明 |
|------|------|------|
| `deps.py` | 依赖注入 | get_current_user, require_permission, require_role |
| `v1/endpoints/auth.py` | 认证接口 | 登录、注册、刷新token、修改密码 |
| `v1/endpoints/health.py` | 健康检查 | 数据库、Redis 健康检查 |

### 🔌 外部客户端 (app/clients/)

| 文件 | 功能 | 支持的服务 |
|------|------|-----------|
| `http.py` | HTTP 客户端 | 任意 REST API（带重试、超时） |
| `llm.py` | LLM 客户端 | OpenAI、OpenRouter、Ollama、DeepSeek、Qwen |

---

## 🎯 使用流程

### 1. 创建新业务模块的文件创建顺序

```
1️⃣ app/models/your_model.py        # 定义数据库模型
2️⃣ alembic revision --autogenerate # 生成迁移脚本
3️⃣ app/schemas/your_schema.py      # 定义 Pydantic Schemas
4️⃣ app/services/your_service.py    # 定义 Repository/Service
5️⃣ app/api/v1/endpoints/your_api.py # 定义 API 接口
6️⃣ app/api/v1/__init__.py          # 注册路由
```

### 2. 请求处理流程

```
📱 客户端请求
    ↓
🔐 Middleware (request_id, logging)
    ↓
🎯 Router (FastAPI routes)
    ↓
🔑 Dependencies (get_current_user, permission check)
    ↓
💼 Endpoint Handler
    ↓
📊 Service/Repository (CRUD operations)
    ↓
🗄️ Database (SQLAlchemy ORM)
    ↓
📤 Response (unified format)
    ↓
📱 客户端收到响应
```

### 3. 认证鉴权流程

```
1. 用户登录 (POST /api/v1/auth/login)
    ↓
2. 返回 access_token + refresh_token
    ↓
3. 客户端存储 token
    ↓
4. 请求时携带 Header: Authorization: Bearer {token}
    ↓
5. Middleware 解析 token → 注入 current_user
    ↓
6. Permission check (require_permission/require_role)
    ↓
7. 业务处理
```

### 4. 多租户数据隔离流程

```
1. 用户登录 → token 中包含 org_id
    ↓
2. 创建数据时自动注入 org_id
    ↓
3. 查询数据时自动过滤 WHERE org_id = current_org_id
    ↓
4. 跨组织访问自动被拦截
```

---

## 📦 依赖说明

### 核心依赖

```
FastAPI     - Web 框架
SQLAlchemy  - ORM
psycopg     - PostgreSQL 异步驱动
Redis       - 缓存
loguru      - 日志
```

### 认证安全

```
python-jose - JWT
passlib     - 密码加密
```

### 外部调用

```
httpx       - HTTP 客户端
tenacity    - 重试机制
```

### 开发工具

```
pytest      - 测试
black       - 代码格式化
ruff        - Linter
alembic     - 数据库迁移
```

---

## 🔍 目录职责说明

| 目录 | 职责 | 不应该包含 |
|------|------|-----------|
| `core/` | 框架核心功能（配置、日志、异常） | 业务逻辑 |
| `db/` | 数据库基础设施（Base、Session、CRUD） | 具体业务模型 |
| `models/` | SQLAlchemy 模型定义 | API 逻辑、Pydantic 模型 |
| `schemas/` | Pydantic 数据验证模型 | SQLAlchemy 模型 |
| `api/` | API 路由和端点 | 复杂业务逻辑 |
| `services/` | 业务逻辑层（Repository、Service） | API 路由 |
| `clients/` | 外部服务客户端 | 业务逻辑 |
| `utils/` | 通用工具函数 | 业务逻辑 |

---

## 🎓 最佳实践

1. **模型定义**：所有业务表继承 `TenantBaseModel`
2. **CRUD 操作**：使用 `TenantCRUDBase` 自动处理多租户
3. **API 接口**：使用 `CurrentUser` 依赖获取当前用户
4. **权限控制**：使用 `require_permission` / `require_role`
5. **错误处理**：抛出自定义异常，由全局处理器统一处理
6. **日志记录**：使用 `get_logger(__name__)`
7. **外部调用**：使用 `http_client` 或 `llm_client`
8. **审计日志**：关键操作调用 `create_audit_log_from_request`

---

## 📚 相关文档

- [完整架构文档](./ARCHITECTURE.md)
- [快速开始指南](./QUICKSTART_CN.md)
- [API 文档](http://localhost:5115/docs)
