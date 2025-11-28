#!/bin/bash

# API 测试脚本

echo "🧪 Testing FastAPI Endpoints..."
echo ""

BASE_URL="${1:-http://localhost:5115}"

echo "📍 Base URL: $BASE_URL"
echo ""

echo "1️⃣  Testing /ping"
curl -s $BASE_URL/ping | python3 -m json.tool
echo ""

echo "2️⃣  Testing /info"
curl -s $BASE_URL/info | python3 -m json.tool
echo ""

echo "3️⃣  Testing /api/v1/health/"
curl -s $BASE_URL/api/v1/health/ | python3 -m json.tool
echo ""

echo "4️⃣  Testing /api/v1/health/redis"
curl -s $BASE_URL/api/v1/health/redis | python3 -m json.tool
echo ""

echo "5️⃣  Testing /api/v1/health/db"
curl -s $BASE_URL/api/v1/health/db | python3 -m json.tool
echo ""

echo "6️⃣  Testing /api/v1/health/full"
curl -s $BASE_URL/api/v1/health/full | python3 -m json.tool
echo ""

echo "✅ All tests completed!"
echo ""
echo "💡 Usage:"
echo "  Local:  ./test_api.sh"
echo "  Remote: ./test_api.sh http://your-server-ip:5115"
