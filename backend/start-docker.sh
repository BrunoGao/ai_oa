#!/bin/bash

# Docker 启动脚本

echo "🐳 Starting application with Docker..."

# 检查 Docker 是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# 检查 Docker Compose 是否安装
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# 选择运行模式
echo "Select mode:"
echo "1) Development (with hot reload)"
echo "2) Production"
read -p "Enter choice [1-2]: " choice

case $choice in
    1)
        echo "🔧 Starting development environment..."
        docker-compose -f docker-compose.dev.yml up -d
        echo "✅ Development environment started!"
        echo "📊 Dashboard: http://localhost:5115"
        echo "📚 API Docs: http://localhost:5115/docs"
        echo "📋 View logs: docker-compose -f docker-compose.dev.yml logs -f app"
        ;;
    2)
        echo "🚀 Starting production environment..."
        docker-compose up -d
        echo "✅ Production environment started!"
        echo "📊 Dashboard: http://localhost:8000"
        echo "📚 API Docs: http://localhost:8000/docs"
        echo "📋 View logs: docker-compose logs -f app"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac
