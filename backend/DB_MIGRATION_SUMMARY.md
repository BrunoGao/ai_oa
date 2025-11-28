# ✅ 数据库版本化方案实施总结

## 🎯 已完成的工作

### 1. ✅ 修复启动错误

**问题**: `database "template" does not exist`

**解决方案**:
- 将数据库名从 `template` 改为 `ljwx_fastapi`
- 创建自动化初始化脚本 `scripts/init_database.sh`
- 支持一键初始化数据库

### 2. ✅ 配置 Alembic 迁移系统

**已创建文件**:
```
alembic/
├── env.py                    # ✅ 环境配置（自动导入所有模型）
├── script.py.mako            # ✅ 迁移模板
├── README                    # ✅ 使用说明
└── versions/                 # ✅ 迁移脚本目录
```

**配置亮点**:
- ✅ 自动从 .env 读取数据库配置
- ✅ 支持日期时间命名：`V2025_01_28_1430__description`
- ✅ 自动导入所有模型以支持 autogenerate
- ✅ 支持 offline 和 online 两种模式

### 3. ✅ 创建初始化脚本

**`scripts/init_database.sh`**:
- 检查 PostgreSQL 是否运行
- 创建数据库（如果不存在）
- 运行 Alembic 迁移
- 提供友好的错误提示

**`scripts/init_data.py`**:
- 创建默认组织（ORG001）
- 创建默认角色（superadmin, admin, user）
- 创建默认权限（user:read, user:create 等）
- 分配权限给角色
- 创建管理员用户（admin / admin123）

### 4. ✅ Docker & K8s 支持

**Dockerfile.migration**:
- 专门用于数据库迁移的轻量镜像
- 只包含迁移相关文件
- 默认命令：`alembic upgrade head`

**k8s/migration-job.yaml**:
- Helm pre-upgrade hook
- initContainer 等待数据库就绪
- 迁移成功后才部署应用
- 失败自动重试（backoffLimit: 3）
- 完成后自动清理（ttlSecondsAfterFinished: 600）

### 5. ✅ 完整文档

**DB_MIGRATION_GUIDE.md** (3000+ 字):
- 核心原则和最佳实践
- 本地开发完整流程
- Docker 部署方案
- K8s 部署与升级流程
- 回滚策略（前滚优先）
- 常见问题 FAQ

**GETTING_STARTED.md**:
- 三步启动指南
- 数据库操作快速命令
- 故障排查
- 下一步建议

### 6. ✅ Makefile 命令

```bash
make db-init        # 初始化数据库
make db-migrate     # 创建迁移
make db-upgrade     # 应用迁移
make db-current     # 查看版本
make db-history     # 查看历史

make docker-build   # 构建镜像
make docker-up      # 启动服务

make quickstart     # 一键启动
```

---

## 📊 架构设计

### 本地开发流程

```
1. 修改模型（app/models/）
    ↓
2. 生成迁移（make db-migrate）
    ↓
3. 检查迁移脚本
    ↓
4. 应用迁移（make db-upgrade）
    ↓
5. 提交到 Git
```

### Docker 部署流程

```
docker-compose up
    ↓
postgres 启动
    ↓
migration 容器运行（alembic upgrade head）
    ↓
迁移成功
    ↓
app 容器启动
```

### K8s 部署流程

```
helm upgrade/install
    ↓
Pre-Upgrade Hook 触发
    ↓
Migration Job 创建
    ↓
initContainer 等待 DB
    ↓
运行 alembic upgrade head
    ↓
迁移成功 → 部署 Deployment
    ↓
滚动升级 Pods
```

---

## 🎯 核心特性

### 1. 脚本版本化

✅ **命名规范**：
```
V{year}_{month}_{day}_{hour}{minute}__{description}.py
```

示例：
```
V2025_01_28_1430__create_user_tables.py
V2025_02_01_0900__add_user_phone_field.py
```

✅ **优点**：
- 时间戳保证全局有序
- 描述清晰易读
- Git 友好

### 2. 版本绑定

```
应用镜像: ljwx-fastapi:1.3.0
    ↕
迁移镜像: ljwx-fastapi-migration:1.3.0
    ↕
Git Tag: v1.3.0
    ↕
迁移脚本: V2025_01_28_1430__add_feature_x
```

### 3. 前滚优先

✅ **优先级**：
1. 用新迁移脚本修复（前滚）
2. 回滚应用版本（不动数据库）
3. 使用数据库备份恢复（最后手段）

### 4. 向前兼容

**示例：重命名字段**

❌ **错误**（一步完成）：
```python
op.alter_column('user', 'name', new_column_name='full_name')
# 应用会崩溃！
```

✅ **正确**（三步走）：
```python
# Step 1 (v1.2.0): 添加新字段
op.add_column('user', sa.Column('full_name', ...))
op.execute("UPDATE user SET full_name = name")

# Step 2 (v1.3.0): 应用改用新字段

# Step 3 (v1.4.0): 删除旧字段
op.drop_column('user', 'name')
```

---

## 🔧 使用示例

### 场景1：添加新字段

```bash
# 1. 修改模型
# app/models/user.py
# class User(BaseDBModel):
#     phone: Mapped[str] = mapped_column(String(20))

# 2. 生成迁移
make db-migrate
# 输入: "add phone field to user"

# 3. 检查生成的脚本
cat alembic/versions/V2025_01_28_1430__add_phone_field_to_user.py

# 4. 应用迁移
make db-upgrade

# 5. 提交
git add alembic/versions/V2025_01_28_1430__add_phone_field_to_user.py
git commit -m "feat: add phone field to user"
```

### 场景2：创建新表

```bash
# 1. 创建模型
# app/models/notification.py

# 2. 生成迁移
make db-migrate
# 输入: "create notification table"

# 3. 应用迁移
make db-upgrade
```

### 场景3：数据迁移

```python
# alembic/versions/V2025_01_28_1500__migrate_user_data.py

def upgrade():
    # 1. 添加新字段
    op.add_column('user', sa.Column('full_name', sa.String(100)))

    # 2. 迁移数据
    connection = op.get_bind()
    connection.execute("""
        UPDATE user
        SET full_name = first_name || ' ' || last_name
        WHERE full_name IS NULL
    """)

    # 3. 设置非空约束
    op.alter_column('user', 'full_name', nullable=False)

def downgrade():
    op.drop_column('user', 'full_name')
```

---

## 🚀 快速命令参考

### 本地开发

```bash
# 一键启动
make quickstart

# 分步执行
make install      # 安装依赖
make db-init      # 初始化数据库
make dev          # 启动应用
```

### 数据库操作

```bash
# 创建迁移
alembic revision --autogenerate -m "description"

# 应用迁移
alembic upgrade head        # 升级到最新
alembic upgrade +1          # 升级一个版本
alembic upgrade <revision>  # 升级到指定版本

# 回滚迁移
alembic downgrade -1        # 回滚一个版本
alembic downgrade <revision> # 回滚到指定版本

# 查看状态
alembic current             # 当前版本
alembic history             # 迁移历史
```

### Docker

```bash
# 构建
docker build -t ljwx-fastapi:latest .
docker build -f Dockerfile.migration -t ljwx-fastapi-migration:latest .

# 运行迁移
docker run --rm ljwx-fastapi-migration:latest

# 启动服务
docker-compose up -d
```

### K8s

```bash
# 部署
kubectl apply -f k8s/migration-job.yaml

# 查看状态
kubectl get jobs
kubectl logs job/ljwx-fastapi-migration -f

# 回滚
kubectl rollout undo deployment/ljwx-fastapi
```

---

## 📋 团队约定

### ✅ 必须遵守

1. 所有 DB 变更必须通过迁移脚本
2. 迁移脚本必须在 PR 中 Review
3. 生产环境部署前在 staging 验证
4. 重要升级前备份数据库
5. 禁止修改已合并的迁移脚本
6. 遵循向前兼容原则

### ❌ 禁止操作

1. 直接在数据库工具修改结构
2. SSH 到生产服务器手动执行 SQL
3. 在一个版本做不可逆变更
4. 跳过迁移直接修改数据库
5. 回滚已应用到生产的迁移

---

## 📚 相关文档

- [完整架构文档](./ARCHITECTURE.md)
- [数据库迁移详细指南](./DB_MIGRATION_GUIDE.md)
- [快速开始指南](./GETTING_STARTED.md)
- [快速开始（业务模块）](./QUICKSTART_CN.md)
- [项目结构说明](./STRUCTURE.md)

---

## 🎉 总结

✅ **已实现**：
- 完整的数据库版本化系统（Alembic）
- 自动化初始化脚本
- Docker & K8s 迁移方案
- 前滚优先的回滚策略
- 详细文档和最佳实践

✅ **可以做到**：
- 优雅升级（零停机）
- 灵活回滚（前滚修复）
- 版本追踪（Git + Alembic）
- 团队协作（PR Review）
- CI/CD 集成（自动测试迁移）

✅ **下一步**：
1. 运行 `make quickstart` 启动项目
2. 创建第一个业务模块
3. 测试数据库迁移流程
4. 部署到生产环境

---

**🎯 核心原则**: 所有变更脚本化、版本绑定、前滚优先

**准备好了？开始使用！** 🚀

```bash
make quickstart
```
