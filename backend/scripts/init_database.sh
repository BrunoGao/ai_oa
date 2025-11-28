#!/bin/bash
# Database initialization script
# 数据库初始化脚本 - 创建数据库、初始化数据

set -e

# Load environment variables
source .env 2>/dev/null || true

# Database configuration
DB_HOST=${DATABASE_HOST:-127.0.0.1}
DB_PORT=${DATABASE_PORT:-5432}
DB_NAME=${DATABASE_NAME:-ljwx_fastapi}
DB_USER=${DATABASE_USER:-postgres}
DB_PASSWORD=${DATABASE_PASSWORD:-postgres}

echo "=================================="
echo "Database Initialization Script"
echo "=================================="
echo "Host: $DB_HOST:$DB_PORT"
echo "Database: $DB_NAME"
echo "User: $DB_USER"
echo "=================================="

# Check if PostgreSQL is running
if ! PGPASSWORD=$DB_PASSWORD psql -h $DB_HOST -p $DB_PORT -U $DB_USER -lqt | cut -d \| -f 1 | grep -qw postgres; then
    echo "❌ Error: Cannot connect to PostgreSQL server at $DB_HOST:$DB_PORT"
    echo "Please ensure PostgreSQL is running:"
    echo "  - macOS: brew services start postgresql"
    echo "  - Linux: sudo systemctl start postgresql"
    echo "  - Docker: docker-compose up -d postgres"
    exit 1
fi

echo "✅ PostgreSQL server is running"

# Create database if not exists
echo "Creating database '$DB_NAME' if not exists..."
PGPASSWORD=$DB_PASSWORD psql -h $DB_HOST -p $DB_PORT -U $DB_USER -tc "SELECT 1 FROM pg_database WHERE datname = '$DB_NAME'" | grep -q 1 || \
PGPASSWORD=$DB_PASSWORD psql -h $DB_HOST -p $DB_PORT -U $DB_USER -c "CREATE DATABASE $DB_NAME OWNER $DB_USER;"

echo "✅ Database '$DB_NAME' is ready"

# Run Alembic migrations
echo "Running database migrations..."
if [ -f "alembic.ini" ]; then
    alembic upgrade head
    echo "✅ Database migrations completed"
else
    echo "⚠️  Warning: alembic.ini not found, skipping migrations"
fi

echo ""
echo "=================================="
echo "✅ Database initialization complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "  1. Run: python scripts/init_data.py (to create initial data)"
echo "  2. Run: python run.py (to start the application)"
echo ""
