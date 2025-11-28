#!/bin/bash

# Docker 停止脚本

echo "🛑 Stopping Docker containers..."

# 选择停止模式
echo "Select environment to stop:"
echo "1) Development"
echo "2) Production"
echo "3) Both"
read -p "Enter choice [1-3]: " choice

case $choice in
    1)
        echo "Stopping development environment..."
        docker-compose -f docker-compose.dev.yml down
        echo "✅ Development environment stopped!"
        ;;
    2)
        echo "Stopping production environment..."
        docker-compose down
        echo "✅ Production environment stopped!"
        ;;
    3)
        echo "Stopping all environments..."
        docker-compose -f docker-compose.dev.yml down
        docker-compose down
        echo "✅ All environments stopped!"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac
