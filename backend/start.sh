#!/bin/bash

# FastAPI 应用启动脚本

echo "🚀 Starting FastAPI Application..."

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# 安装依赖
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# 检查 .env 文件
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found, copying from .env.example"
    cp .env.example .env
    echo "⚠️  Please edit .env file with your configuration"
fi

# 创建日志目录
mkdir -p logs

# 启动应用
echo "✅ Starting application with hot reload..."
python run.py
