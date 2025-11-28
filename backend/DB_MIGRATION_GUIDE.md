# 🗄️ 数据库迁移与版本化指南

## 📋 目录

- [核心原则](#核心原则)
- [工具选型：Alembic](#工具选型alembic)
- [目录结构](#目录结构)
- [本地开发流程](#本地开发流程)
- [Docker 部署](#docker-部署)
- [K8s 部署与升级](#k8s-部署与升级)
- [回滚策略](#回滚策略)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

---

## 核心原则

### 1. 所有变更必须脚本化

❌ **禁止**：
- 直接在数据库工具（DBeaver/Navicat）里修改表结构
- SSH 到生产服务器手动执行 SQL

✅ **必须**：
- 所有结构变更通过 Alembic 迁移脚本
- 脚本受 Git 版本控制
- CI/CD 自动验证

### 2. 版本绑定

```
应用版本: app:1.3.0
    ↓
数据库版本: V2025_01_15_1430__add_user_index
    ↓
Git Tag: v1.3.0
```

每个镜像版本对应一组确定的迁移脚本。

### 3. 前滚优先

- ✅ 优先：用新迁移脚本修复问题（前滚）
- ⚠️  次选：回滚应用版本（不回滚数据库）
- 🚨 最后：使用数据库备份恢复（需要预案）

---

## 工具选型：Alembic

**为什么选择 Alembic？**

- ✅ SQLAlchemy 官方迁移工具
- ✅ 支持自动生成迁移脚本（autogenerate）
- ✅ 支持向下回滚（downgrade）
- ✅ Python 原生，与 FastAPI 无缝集成
- ✅ 版本历史记录在数据库表 `alembic_version`

**对比其他工具**：

| 工具 | 语言 | 自动生成 | 回滚支持 | 适用项目 |
|------|------|---------|---------|---------|
| Alembic | Python | ✅ | ✅ | FastAPI/SQLAlchemy |
| Flyway | Java/Any | ❌ | ❌ | Spring Boot/通用 |
| Liquibase | Java/XML | ❌ | ✅ | Spring Boot |

---

## 目录结构

```
ljwx-fastapi/
├── alembic/                          # Alembic 配置目录
│   ├── env.py                        # 环境配置
│   ├── script.py.mako                # 迁移脚本模板
│   ├── README                        # Alembic 使用说明
│   └── versions/                     # 迁移脚本目录
│       ├── V2025_01_15_1430__initial_schema.py
│       ├── V2025_01_20_0900__add_user_index.py
│       └── V2025_02_01_1015__add_audit_table.py
│
├── alembic.ini                       # Alembic 配置文件
├── scripts/
│   ├── init_database.sh              # 数据库初始化脚本
│   └── init_data.py                  # 初始数据填充脚本
│
├── k8s/
│   └── migration-job.yaml            # K8s 迁移 Job
│
├── Dockerfile.migration              # 迁移专用镜像
└── DB_MIGRATION_GUIDE.md             # 本文档
```

---

## 本地开发流程

### 1. 初始化数据库

```bash
# 确保 PostgreSQL 运行
brew services start postgresql  # macOS
# 或
docker-compose up -d postgres   # Docker

# 创建数据库并运行迁移
bash scripts/init_database.sh

# 填充初始数据
python scripts/init_data.py
```

**`init_database.sh` 会做什么？**
1. 检查 PostgreSQL 是否运行
2. 创建数据库（如果不存在）
3. 运行 Alembic 迁移（`alembic upgrade head`）

**`init_data.py` 会做什么？**
1. 创建默认组织
2. 创建默认角色和权限
3. 创建管理员用户（username: admin, password: admin123）

### 2. 修改数据库结构

#### 场景A：修改现有模型

```python
# app/models/user.py
class User(BaseDBModel):
    # ... existing fields ...

    # 新增字段
    phone: Mapped[Optional[str]] = mapped_column(String(20), comment="手机号")
```

#### 场景B：创建新表

```python
# app/models/notification.py
from app.db.base import TenantBaseModel

class Notification(TenantBaseModel):
    __tablename__ = "notification"

    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)
```

### 3. 生成迁移脚本

```bash
# 自动生成迁移（推荐）
alembic revision --autogenerate -m "add phone field to user"

# 输出示例:
# Generating alembic/versions/V2025_01_15_1430__add_phone_field_to_user.py ... done
```

### 4. 检查并编辑迁移脚本

⚠️ **重要**：自动生成的脚本不一定完美，必须人工检查！

```python
# alembic/versions/V2025_01_15_1430__add_phone_field_to_user.py

def upgrade() -> None:
    # 检查这里的 SQL 是否正确
    op.add_column('user', sa.Column('phone', sa.String(length=20), nullable=True, comment='手机号'))


def downgrade() -> None:
    # 确保 downgrade 也正确实现
    op.drop_column('user', 'phone')
```

**常见需要手动调整的情况**：
- 数据迁移（从旧列复制到新列）
- 复杂的表结构变更
- 添加索引时需要考虑性能
- 外键约束的添加/删除

### 5. 应用迁移

```bash
# 升级到最新版本
alembic upgrade head

# 查看当前版本
alembic current

# 查看迁移历史
alembic history

# 回滚一个版本
alembic downgrade -1
```

### 6. 提交到 Git

```bash
git add alembic/versions/V2025_01_15_1430__add_phone_field_to_user.py
git commit -m "feat: add phone field to user model"
```

---

## Docker 部署

### 方式A：应用镜像包含迁移（简单）

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy application
COPY . .

# Install dependencies
RUN pip install -r requirements.txt

# Entrypoint: run migrations then start app
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
```

**优点**：简单，单镜像
**缺点**：迁移失败会影响应用启动

### 方式B：独立迁移镜像（推荐）

```dockerfile
# Dockerfile.migration
FROM python:3.11-slim

WORKDIR /app

# Only copy migration-related files
COPY requirements.txt .
COPY alembic.ini .
COPY alembic/ alembic/
COPY app/ app/

RUN pip install -r requirements.txt

CMD ["alembic", "upgrade", "head"]
```

**使用方式**：

```bash
# 构建迁移镜像
docker build -f Dockerfile.migration -t ljwx-fastapi-migration:1.3.0 .

# 运行迁移
docker run --rm \
  -e DATABASE_HOST=postgres \
  -e DATABASE_NAME=ljwx_fastapi \
  -e DATABASE_USER=postgres \
  -e DATABASE_PASSWORD=postgres \
  ljwx-fastapi-migration:1.3.0
```

**docker-compose 示例**：

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: ljwx_fastapi
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres

  migration:
    image: ljwx-fastapi-migration:latest
    depends_on:
      - postgres
    environment:
      DATABASE_HOST: postgres
      DATABASE_NAME: ljwx_fastapi
      DATABASE_USER: postgres
      DATABASE_PASSWORD: postgres
    command: ["alembic", "upgrade", "head"]

  app:
    image: ljwx-fastapi:latest
    depends_on:
      migration:
        condition: service_completed_successfully
    ports:
      - "8000:8000"
```

---

## K8s 部署与升级

### 架构设计

```
Helm Release v1.3.0
    │
    ├── Pre-Upgrade Hook: Migration Job
    │   ├── Wait for DB ready (initContainer)
    │   ├── Run: alembic upgrade head
    │   └── Success → Continue deployment
    │
    └── Main Deployment
        └── Application Pods (rolling update)
```

### 1. 创建迁移 Job

参考 `k8s/migration-job.yaml`:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: ljwx-fastapi-migration-{{ .Release.Revision }}
  annotations:
    helm.sh/hook: pre-upgrade,pre-install
    helm.sh/hook-weight: "-5"
spec:
  template:
    spec:
      initContainers:
        - name: wait-for-db
          image: postgres:15-alpine
          command: ["sh", "-c", "until pg_isready -h $DB_HOST; do sleep 2; done"]

      containers:
        - name: migration
          image: ljwx-fastapi-migration:{{ .Values.image.tag }}
          command: ["alembic", "upgrade", "head"]
          env:
            - name: DATABASE_HOST
              valueFrom:
                configMapKeyRef: ...
```

### 2. 部署流程

```bash
# 1. 构建镜像
docker build -t ljwx-fastapi:1.3.0 .
docker build -f Dockerfile.migration -t ljwx-fastapi-migration:1.3.0 .

# 2. 推送到镜像仓库
docker push your-registry/ljwx-fastapi:1.3.0
docker push your-registry/ljwx-fastapi-migration:1.3.0

# 3. 更新 Helm values
cat > values.yaml <<EOF
image:
  repository: your-registry/ljwx-fastapi
  tag: "1.3.0"
  pullPolicy: IfNotPresent

database:
  host: postgres-service
  name: ljwx_fastapi
  user: postgres
  password: your-password
EOF

# 4. 部署（Helm 会自动运行 pre-upgrade hook）
helm upgrade --install ljwx-fastapi ./helm \
  -f values.yaml \
  --namespace production

# 输出示例:
# NAME: ljwx-fastapi
# LAST DEPLOYED: 2025-01-15 14:30:00
# NAMESPACE: production
# STATUS: deployed
# REVISION: 3
#
# NOTES:
# ✅ Migration job completed successfully
# ✅ Application deployed
```

### 3. 监控迁移进度

```bash
# 查看迁移 Job 状态
kubectl get jobs -n production | grep migration

# 查看迁移日志
kubectl logs -n production job/ljwx-fastapi-migration-3 -f

# 输出示例:
# ===================================
# Starting database migration...
# ===================================
# Database: ljwx_fastapi
# Version: 1.3.0
#
# Current database version:
# V2025_01_10_1200__initial_schema (head)
#
# Running migrations...
# INFO  [alembic.runtime.migration] Running upgrade V2025_01_10_1200 -> V2025_01_15_1430, add phone field to user
#
# ===================================
# ✅ Migration completed successfully!
# ===================================
```

### 4. 失败处理

如果迁移失败：

```bash
# 查看错误日志
kubectl logs -n production job/ljwx-fastapi-migration-3

# Job 会自动重试（backoffLimit: 3）
kubectl describe job -n production ljwx-fastapi-migration-3

# 如果需要手动修复
kubectl delete job -n production ljwx-fastapi-migration-3

# 修复脚本后重新部署
helm upgrade ...
```

---

## 回滚策略

### 原则：向前兼容 > 应用回滚 > 数据库回滚

### 场景1：应用 Bug（不涉及数据库）

```bash
# 只回滚应用版本
helm rollback ljwx-fastapi 2

# 数据库不动（因为新字段是向前兼容的）
```

### 场景2：迁移脚本错误

#### 选项A：前滚修复（推荐）

```bash
# 1. 创建修复迁移
alembic revision -m "fix user phone field"

# 2. 编辑迁移脚本
# alembic/versions/V2025_01_15_1500__fix_user_phone_field.py
def upgrade():
    # 修复之前的错误
    op.alter_column('user', 'phone', type_=sa.String(30))  # 扩大长度

# 3. 部署新版本（包含修复）
```

#### 选项B：回滚迁移（慎用）

```bash
# 1. 回滚迁移
alembic downgrade -1

# 2. 修改迁移脚本
# 3. 重新应用
alembic upgrade head
```

⚠️ **注意**：生产环境已经运行的迁移**不建议回滚**，优先前滚修复。

### 场景3：数据库损坏

🚨 **需要数据库备份恢复**

```bash
# 1. 停止应用
kubectl scale deployment ljwx-fastapi --replicas=0

# 2. 恢复数据库备份
# PostgreSQL PITR / 快照恢复

# 3. 确认数据库版本
psql -c "SELECT * FROM alembic_version;"

# 4. 回滚应用到对应版本
helm rollback ljwx-fastapi <revision>
```

---

## 最佳实践

### 1. 迁移脚本命名

✅ **推荐**（已配置）：
```
V2025_01_15_1430__add_user_phone_field.py
V2025_02_01_0900__create_notification_table.py
```

**格式**：`V{year}_{month}_{day}_{hour}{minute}__{description}`

**优点**：
- 时间戳保证全局有序
- 描述清晰
- 便于 Code Review

### 2. 向前兼容原则

#### ✅ 安全的变更

```python
# 1. 添加可空字段
op.add_column('user', sa.Column('phone', sa.String(20), nullable=True))

# 2. 添加带默认值的字段
op.add_column('user', sa.Column('status', sa.String(20), server_default='active'))

# 3. 创建新表
op.create_table('notification', ...)

# 4. 添加索引（使用 CONCURRENTLY 避免锁表）
op.create_index('ix_user_phone', 'user', ['phone'], postgresql_concurrently=True)
```

#### ⚠️ 需要分步的变更

**场景：重命名字段**

```python
# ❌ 错误：一步完成（应用会崩溃）
op.alter_column('user', 'name', new_column_name='full_name')

# ✅ 正确：三步走

# Step 1 (V2025_01_15_1000): 添加新字段
def upgrade():
    op.add_column('user', sa.Column('full_name', sa.String(100), nullable=True))
    # 数据迁移
    op.execute("UPDATE user SET full_name = name WHERE full_name IS NULL")

# Step 2 (部署 v1.3.0): 应用同时读写两个字段

# Step 3 (V2025_01_20_1000): 删除旧字段
def upgrade():
    op.drop_column('user', 'name')
```

### 3. 数据迁移

```python
# 示例：将用户的 name 拆分为 first_name 和 last_name

def upgrade():
    # 1. 添加新字段
    op.add_column('user', sa.Column('first_name', sa.String(50), nullable=True))
    op.add_column('user', sa.Column('last_name', sa.String(50), nullable=True))

    # 2. 数据迁移（使用原生 SQL）
    connection = op.get_bind()
    connection.execute("""
        UPDATE user
        SET
            first_name = SPLIT_PART(name, ' ', 1),
            last_name = SPLIT_PART(name, ' ', 2)
        WHERE first_name IS NULL
    """)

    # 3. （可选）设置 NOT NULL 约束
    op.alter_column('user', 'first_name', nullable=False)
    op.alter_column('user', 'last_name', nullable=False)


def downgrade():
    # 恢复原状
    op.execute("UPDATE user SET name = first_name || ' ' || last_name WHERE name IS NULL")
    op.drop_column('user', 'first_name')
    op.drop_column('user', 'last_name')
```

### 4. 性能考虑

#### 大表添加字段

```python
# ❌ 错误：锁表时间过长
op.add_column('user', sa.Column('phone', sa.String(20), nullable=False, server_default=''))

# ✅ 正确：分两步
# Step 1: 添加可空字段（快速）
op.add_column('user', sa.Column('phone', sa.String(20), nullable=True))

# Step 2: 后台填充数据，然后设置 NOT NULL
```

#### 添加索引

```python
# ❌ 错误：锁表
op.create_index('ix_user_email', 'user', ['email'])

# ✅ 正确：并发创建（PostgreSQL）
op.create_index('ix_user_email', 'user', ['email'], postgresql_concurrently=True)
```

### 5. 测试迁移

```bash
# 1. 在开发环境测试
alembic upgrade head
alembic downgrade -1
alembic upgrade head

# 2. 在 CI 中自动测试
# .github/workflows/ci.yml
jobs:
  test-migration:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
    steps:
      - name: Test migration
        run: |
          alembic upgrade head
          alembic downgrade base
          alembic upgrade head
```

---

## 常见问题

### Q1: 如何查看当前数据库版本？

```bash
# 方法1：Alembic 命令
alembic current

# 方法2：直接查询数据库
psql -d ljwx_fastapi -c "SELECT * FROM alembic_version;"
```

### Q2: 迁移失败后如何清理？

```bash
# 1. 查看失败原因
alembic history

# 2. 手动修复数据库（如果需要）
psql -d ljwx_fastapi

# 3. 标记为已完成（慎用！）
alembic stamp head
```

### Q3: 如何在多个环境使用不同的迁移？

不推荐！所有环境应该使用相同的迁移脚本。

但如果确实需要：

```python
# alembic/env.py
from app.core.config import settings

def run_migrations_online():
    if settings.environment == "production":
        # 生产环境特殊处理
        pass
```

### Q4: 本地数据库和远程数据库版本不一致怎么办？

```bash
# 查看本地和远程的差异
alembic history

# 将本地升级到和远程一致
alembic upgrade <revision>

# 或者重建本地数据库
dropdb ljwx_fastapi
createdb ljwx_fastapi
alembic upgrade head
python scripts/init_data.py
```

### Q5: 如何处理并行开发的迁移冲突？

```bash
# 场景：两个分支都创建了新的迁移

# 分支 A: V2025_01_15_1000__add_user_phone.py
# 分支 B: V2025_01_15_1030__add_user_address.py

# 合并后需要处理"multiple head revisions"错误

# 解决方法：创建 merge migration
alembic merge heads -m "merge parallel migrations"
```

---

## 🚀 快速参考

### 常用命令

```bash
# 初始化
alembic init alembic

# 创建迁移
alembic revision --autogenerate -m "description"

# 应用迁移
alembic upgrade head           # 升级到最新
alembic upgrade +1             # 升级一个版本
alembic upgrade <revision>     # 升级到指定版本

# 回滚迁移
alembic downgrade -1           # 回滚一个版本
alembic downgrade <revision>   # 回滚到指定版本
alembic downgrade base         # 回滚所有

# 查看状态
alembic current                # 当前版本
alembic history                # 迁移历史
alembic show <revision>        # 查看具体迁移
```

### 团队约定

1. ✅ 所有 DB 变更必须通过迁移脚本
2. ✅ 迁移脚本必须在 PR 中 Review
3. ✅ 生产环境部署前必须在 staging 环境验证
4. ✅ 重要升级前必须备份数据库
5. ✅ 禁止修改已合并到 main 的迁移脚本
6. ✅ 遵循向前兼容原则

---

## 📚 相关文档

- [Alembic 官方文档](https://alembic.sqlalchemy.org/)
- [SQLAlchemy 2.0 文档](https://docs.sqlalchemy.org/)
- [PostgreSQL 迁移最佳实践](https://www.postgresql.org/docs/current/ddl-alter.html)
- [项目架构文档](./ARCHITECTURE.md)

---

**最后更新**: 2025-01-28
