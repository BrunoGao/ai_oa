# 🚀 快速开始指南

## ✅ 问题已修复

**原问题**: `database "template" does not exist`

**解决方案**:
1. ✅ 数据库名已更改为 `ljwx_fastapi`
2. ✅ 创建了自动初始化脚本
3. ✅ 配置了完整的 Alembic 迁移系统

---

## 📋 前置要求

确保已安装：
- Python 3.11+
- PostgreSQL 15+
- Redis 7+ (可选)

### macOS 安装

```bash
brew install postgresql@15 redis
brew services start postgresql@15
brew services start redis
```

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install postgresql-15 redis-server
sudo systemctl start postgresql
sudo systemctl start redis
```

---

## 🎯 三步启动

### 方式一：使用 Makefile（推荐）

```bash
# 一键启动（安装依赖 + 初始化数据库 + 启动应用）
make quickstart
```

完成！访问 http://localhost:5115/docs

### 方式二：手动步骤

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 初始化数据库
make db-init

# 3. 启动应用
make dev
```

---

## 🗄️ 数据库操作

### 快速命令

```bash
# 初始化数据库（创建DB + 运行迁移 + 填充数据）
make db-init

# 创建新的迁移
make db-migrate
# 提示输入: "add phone field to user"

# 应用迁移
make db-upgrade

# 查看当前版本
make db-current

# 查看迁移历史
make db-history
```

### 手动操作

```bash
# 创建数据库
createdb ljwx_fastapi

# 运行迁移
alembic upgrade head

# 填充初始数据
python scripts/init_data.py
```

---

## 🔑 默认账号

初始化完成后，可以使用以下账号登录：

```
Username: admin
Password: admin123
Email: admin@example.com
```

**测试登录**：

```bash
curl -X POST "http://localhost:5115/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

---

## 📝 数据库迁移工作流

### 1. 修改模型

```python
# app/models/user.py
class User(BaseDBModel):
    # ... existing fields ...

    # 新增字段
    phone: Mapped[Optional[str]] = mapped_column(String(20))
```

### 2. 生成迁移

```bash
make db-migrate
# 输入: "add phone field to user"
```

### 3. 检查迁移文件

```bash
# 文件位置: alembic/versions/V2025_01_28_xxxx__add_phone_field_to_user.py
```

**⚠️ 重要**：务必检查自动生成的迁移脚本！

### 4. 应用迁移

```bash
make db-upgrade
```

### 5. 提交到 Git

```bash
git add alembic/versions/V2025_01_28_xxxx__add_phone_field_to_user.py
git commit -m "feat: add phone field to user"
```

---

## 🐳 Docker 部署

### 本地开发

```bash
# 启动所有服务（PostgreSQL + Redis + App）
make docker-up

# 查看日志
make docker-logs

# 停止服务
make docker-down
```

### 构建镜像

```bash
# 构建应用镜像和迁移镜像
make docker-build

# 手动构建
docker build -t ljwx-fastapi:1.0.0 .
docker build -f Dockerfile.migration -t ljwx-fastapi-migration:1.0.0 .
```

---

## ☸️ Kubernetes 部署

### 部署流程

```bash
# 1. 构建并推送镜像
docker build -t your-registry/ljwx-fastapi:1.0.0 .
docker build -f Dockerfile.migration -t your-registry/ljwx-fastapi-migration:1.0.0 .
docker push your-registry/ljwx-fastapi:1.0.0
docker push your-registry/ljwx-fastapi-migration:1.0.0

# 2. 部署 Migration Job
kubectl apply -f k8s/migration-job.yaml

# 3. 等待迁移完成
kubectl wait --for=condition=complete --timeout=300s job/ljwx-fastapi-migration

# 4. 部署应用
kubectl apply -f k8s/deployment.yaml
```

### 升级流程

```bash
# 1. 更新镜像版本
# k8s/migration-job.yaml 中修改 image tag

# 2. 应用新配置（会自动触发 pre-upgrade hook）
kubectl apply -f k8s/migration-job.yaml

# 3. 查看迁移日志
kubectl logs job/ljwx-fastapi-migration -f
```

---

## 🔧 常用 Makefile 命令

```bash
make help           # 显示所有命令
make install        # 安装依赖
make dev            # 启动开发服务器
make test           # 运行测试
make clean          # 清理缓存

make db-init        # 初始化数据库
make db-migrate     # 创建迁移
make db-upgrade     # 应用迁移
make db-current     # 查看当前版本
make db-history     # 查看迁移历史

make docker-build   # 构建 Docker 镜像
make docker-up      # 启动 Docker 服务
make docker-down    # 停止 Docker 服务
make docker-logs    # 查看 Docker 日志

make quickstart     # 一键启动（推荐）
```

---

## 📚 详细文档

- [完整架构文档](./ARCHITECTURE.md) - 系统架构详解
- [数据库迁移指南](./DB_MIGRATION_GUIDE.md) - 数据库版本化完整指南
- [快速开始](./QUICKSTART_CN.md) - 创建业务模块示例
- [项目结构](./STRUCTURE.md) - 目录结构说明

---

## 🐛 故障排查

### 问题1: 无法连接数据库

```bash
# 检查 PostgreSQL 是否运行
pg_isready

# macOS 启动
brew services start postgresql@15

# Linux 启动
sudo systemctl start postgresql

# 检查配置
cat .env | grep DATABASE
```

### 问题2: 数据库已存在但无法启动

```bash
# 重置数据库
dropdb ljwx_fastapi
make db-init
```

### 问题3: 迁移失败

```bash
# 查看当前版本
alembic current

# 查看错误详情
alembic upgrade head

# 回滚一个版本
alembic downgrade -1

# 手动修复后重新升级
alembic upgrade head
```

### 问题4: 权限问题

```bash
# 确保数据库用户有权限
psql -U postgres -c "ALTER USER postgres WITH SUPERUSER;"
```

---

## 🎓 下一步

1. ✅ **阅读架构文档** - 了解系统设计
2. ✅ **创建第一个业务模块** - 参考 `QUICKSTART_CN.md`
3. ✅ **学习数据库迁移** - 参考 `DB_MIGRATION_GUIDE.md`
4. ✅ **部署到生产环境** - K8s 部署指南

---

## 💡 提示

- 使用 `make help` 查看所有可用命令
- 使用 `make quickstart` 一键启动项目
- 数据库迁移前务必检查生成的脚本
- 生产环境部署前在 staging 环境测试
- 重要升级前备份数据库

---

**准备好了吗？开始构建你的应用！** 🚀

```bash
make quickstart
```
