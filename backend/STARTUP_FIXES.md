# 启动问题修复记录

## 问题总结

在运行 `make quickstart` 时遇到了几个启动问题，现已全部修复。

---

## 问题 1: 数据库名称错误

**错误信息**:
```
database "template" does not exist
```

**原因**: `.env` 文件中数据库名设置为 `template`，但该数据库不存在。

**解决方案**:
```bash
# 修改 .env 文件
DATABASE_NAME=ljwx_fastapi
```

**修复文件**: `.env`

---

## 问题 2: 数据表不存在

**错误信息**:
```
(psycopg.errors.UndefinedTable) relation "organization" does not exist
```

**原因**: Alembic 已配置但未生成和应用初始迁移脚本。

**解决方案**:
```bash
# 1. 生成初始迁移
alembic revision --autogenerate -m "initial schema"

# 2. 应用迁移
alembic upgrade head
```

**生成的文件**: `alembic/versions/V2025_11_28_2037__initial_schema.py`

---

## 问题 3: bcrypt 版本兼容性

**错误信息**:
```
password cannot be longer than 72 bytes
```

**原因**: bcrypt 5.0.0 与 passlib 存在兼容性问题。

**解决方案**:
```bash
# 降级到 bcrypt 4.3.0
pip install --upgrade 'bcrypt>=4.0.0,<5.0.0'
```

**修复文件**: `requirements.txt` - 添加 `bcrypt>=4.0.0,<5.0.0`

---

## 问题 4: 缺少 email-validator

**错误信息**:
```
ImportError: email-validator is not installed, run `pip install 'pydantic[email]'`
```

**原因**: 虽然 requirements.txt 中有 `pydantic[email]`，但 extras 语法未正确安装 email-validator。

**解决方案**:
```bash
pip install email-validator
```

**修复文件**: `requirements.txt` - 显式添加 `email-validator>=2.0.0`

---

## 修复后的完整启动流程

### 方式 1: 使用虚拟环境（推荐）

```bash
# 1. 激活虚拟环境
source venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 初始化数据库
bash scripts/init_database.sh
python scripts/init_data.py

# 4. 启动服务
python run.py
```

### 方式 2: 使用 Docker

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f app
```

---

## 验证系统正常运行

### 1. 检查服务是否启动

```bash
curl -s -o /dev/null -w "%{http_code}" http://localhost:5115/docs
# 应该返回: 200
```

### 2. 测试登录接口

```bash
curl -X POST "http://localhost:5115/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

**期望结果**:
```json
{
  "code": 0,
  "message": "登录成功",
  "data": {
    "access_token": "eyJ...",
    "refresh_token": "eyJ...",
    "token_type": "bearer",
    "expires_in": 1800,
    "user": {
      "id": 1,
      "username": "admin",
      "email": "admin@example.com",
      "full_name": "系统管理员",
      "org_id": 2,
      "roles": ["superadmin"],
      "permissions": [...],
      "is_superuser": true
    }
  },
  "trace_id": "..."
}
```

### 3. 访问 API 文档

浏览器打开: http://localhost:5115/docs

---

## 关键修复文件

| 文件 | 修复内容 |
|------|---------|
| `.env` | 数据库名改为 `ljwx_fastapi` |
| `alembic/versions/V2025_11_28_2037__initial_schema.py` | 初始数据库迁移脚本 |
| `requirements.txt` | 添加 `bcrypt>=4.0.0,<5.0.0` 和 `email-validator>=2.0.0` |

---

## 默认账号信息

初始化完成后的默认管理员账号：

```
用户名: admin
密码: admin123
邮箱: admin@example.com
组织: 默认组织 (ORG001)
角色: 超级管理员
```

---

## 服务启动成功标志

当看到以下日志时，说明服务启动成功：

```
🚀 Starting 灵境万象FastAPI v1.0.0
📦 Environment: development
🗄️  Database: ljwx_fastapi
✅ Database initialized
✅ Redis connected
🌐 Server running on http://0.0.0.0:5115
📚 API docs: http://0.0.0.0:5115/docs
```

---

## 已知警告（可忽略）

### bcrypt 版本读取警告

```
(trapped) error reading bcrypt version
AttributeError: module 'bcrypt' has no attribute '__about__'
```

**说明**: 这是 passlib 尝试以旧方式读取 bcrypt 版本导致的，不影响功能。bcrypt 4.3.0 已移除 `__about__` 属性，但 passlib 仍能正常工作。

---

## 故障排查

### 如果数据库连接失败

```bash
# 检查 PostgreSQL 是否运行
pg_isready

# macOS 启动
brew services start postgresql@15

# Linux 启动
sudo systemctl start postgresql
```

### 如果迁移失败

```bash
# 查看当前版本
alembic current

# 重新运行迁移
alembic upgrade head

# 如需重置数据库
dropdb ljwx_fastapi
bash scripts/init_database.sh
python scripts/init_data.py
```

---

## 总结

所有问题已修复，系统现已正常运行：

1. ✅ 数据库名称已更正
2. ✅ 初始迁移脚本已生成并应用
3. ✅ bcrypt 版本兼容性已解决
4. ✅ email-validator 已安装
5. ✅ 初始数据已导入
6. ✅ 服务启动成功
7. ✅ API 接口正常响应

**准备就绪！开始使用！** 🚀

```bash
# 快速启动
source venv/bin/activate
python run.py

# 访问
# - API 文档: http://localhost:5115/docs
# - 登录: admin / admin123
```
