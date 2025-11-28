# 快速启动指南

## 🎯 本地开发（推荐）

### 前置条件
- Python 3.11+
- PostgreSQL 15+ (运行在 127.0.0.1:5432)
- Redis 7+ (运行在 127.0.0.1:6379)
- 数据库名称: `template`

### 一键启动

```bash
# 1. 进入项目目录
cd ljwx-fastapi

# 2. 使用启动脚本（自动创建虚拟环境和安装依赖）
./start.sh
```

### 手动启动

```bash
# 1. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 启动应用（支持热更新）
python run.py
# 或者
uvicorn app.main:app --reload
```

### 访问应用

- **Dashboard**: http://localhost:5115
- **API 文档**: http://localhost:5115/docs
- **健康检查**: http://localhost:5115/api/v1/health/full

---

## 🐳 Docker 部署

### 开发模式（带热更新）

```bash
# 启动所有服务（FastAPI + PostgreSQL + Redis）
./start-docker.sh
# 选择 1 (Development)

# 或者直接使用 docker-compose
docker-compose -f docker-compose.dev.yml up -d

# 查看日志
docker-compose -f docker-compose.dev.yml logs -f app
```

### 生产模式

```bash
# 启动生产环境
./start-docker.sh
# 选择 2 (Production)

# 或者
docker-compose up -d
```

### 停止服务

```bash
./stop-docker.sh

# 或者
docker-compose -f docker-compose.dev.yml down
```

---

## 📋 Makefile 命令

```bash
make help          # 显示帮助信息
make install       # 安装依赖
make dev           # 开发模式运行
make test          # 运行测试
make docker-up     # 启动 Docker 开发环境
make docker-down   # 停止 Docker 环境
make docker-logs   # 查看 Docker 日志
```

---

## 🔧 配置说明

### .env 文件

项目已包含默认的 `.env` 配置文件，默认配置：

```bash
# 数据库配置
DATABASE_HOST=127.0.0.1
DATABASE_PORT=5432
DATABASE_NAME=template
DATABASE_USER=postgres
DATABASE_PASSWORD=postgres

# Redis 配置
REDIS_HOST=127.0.0.1
REDIS_PORT=6379

# 应用配置
DEBUG=true
RELOAD=true  # 热更新开关
PORT=8000
```

如需修改配置，直接编辑 `.env` 文件即可。

---

## ✅ 健康检查

启动后测试各个健康检查端点：

```bash
# 基础健康检查
curl http://localhost:5115/api/v1/health/

# 数据库健康检查
curl http://localhost:5115/api/v1/health/db

# Redis 健康检查
curl http://localhost:5115/api/v1/health/redis

# 完整系统健康检查
curl http://localhost:5115/api/v1/health/full
```

---

## 🎨 项目特性

✅ **热更新** - 代码修改后自动重载
✅ **.env 配置** - 所有配置统一管理
✅ **PostgreSQL** - 异步数据库支持
✅ **Redis 缓存** - 高性能缓存
✅ **Docker 支持** - 一键容器化部署
✅ **API 文档** - 自动生成 Swagger/ReDoc
✅ **类型提示** - 完整的类型注解
✅ **测试支持** - pytest 测试框架

---

## 🆘 常见问题

### Q: 数据库连接失败？
A: 确保 PostgreSQL 已启动并创建了 `template` 数据库：
```sql
CREATE DATABASE template;
```

### Q: Redis 连接失败？
A: 确保 Redis 服务已启动：
```bash
# macOS
brew services start redis

# Linux
sudo systemctl start redis
```

### Q: 如何修改端口？
A: 编辑 `.env` 文件中的 `PORT=5115` 即可

### Q: 如何关闭热更新？
A: 编辑 `.env` 文件，设置 `RELOAD=false`

---

## 📚 下一步

- 查看 [README.md](README.md) 了解完整文档
- 访问 http://localhost:5115/docs 查看 API 文档
- 在 `app/api/v1/endpoints/` 添加新的 API 端点
- 在 `app/models/` 添加数据库模型

享受编码吧！🚀
