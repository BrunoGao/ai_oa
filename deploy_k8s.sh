#!/bin/bash

###############################################################################
# FastAPI Template - Kubernetes 部署脚本
# 功能: 部署应用到 Kubernetes 集群
# 使用: ./deploy_k8s.sh [environment] [version]
# 示例: ./deploy_k8s.sh dev v1.0.0
###############################################################################

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 默认配置
ENVIRONMENT=${1:-dev}
VERSION=${2:-latest}
K8S_DIR="./k8s"

# 日志函数
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 显示使用说明
show_usage() {
    echo "使用方法: $0 [environment] [version]"
    echo ""
    echo "参数:"
    echo "  environment    部署环境: dev | prod (默认: dev)"
    echo "  version        镜像版本号 (默认: latest)"
    echo ""
    echo "示例:"
    echo "  $0 dev                    # 部署开发环境，使用 latest 版本"
    echo "  $0 prod v1.0.0            # 部署生产环境，使用 v1.0.0 版本"
    echo ""
    echo "环境变量配置:"
    echo "  请在部署前配置 .env.k8s.${ENVIRONMENT} 文件"
    echo ""
}

# 检查参数
if [ "$1" == "-h" ] || [ "$1" == "--help" ]; then
    show_usage
    exit 0
fi

if [ "$ENVIRONMENT" != "dev" ] && [ "$ENVIRONMENT" != "prod" ]; then
    log_error "无效的环境: $ENVIRONMENT (必须是 dev 或 prod)"
    show_usage
    exit 1
fi

# 检查 kubectl
check_kubectl() {
    if ! command -v kubectl &> /dev/null; then
        log_error "kubectl 未安装"
        exit 1
    fi

    # 检查集群连接
    if ! kubectl cluster-info &> /dev/null; then
        log_error "无法连接到 Kubernetes 集群"
        exit 1
    fi

    log_success "kubectl 检查通过"
}

# 加载环境配置
load_env() {
    local ENV_FILE=".env.k8s.${ENVIRONMENT}"

    if [ ! -f "$ENV_FILE" ]; then
        log_warning "环境配置文件不存在: $ENV_FILE"
        log_info "使用默认配置创建配置文件"

        # 创建默认配置
        cat > "$ENV_FILE" <<EOF
# K8s 部署配置 - ${ENVIRONMENT} 环境
ENVIRONMENT=${ENVIRONMENT}
VERSION=${VERSION}
DEBUG=false

# 域名配置
DOMAIN=localhost

# 数据库配置
DATABASE_NAME=template_${ENVIRONMENT}
DATABASE_USER=postgres
DATABASE_PASSWORD=CHANGE_THIS_PASSWORD

# Redis 配置
REDIS_PASSWORD=

# 安全配置
SECRET_KEY=CHANGE_THIS_SECRET_KEY

# 副本数量
BACKEND_REPLICAS=2
FRONTEND_REPLICAS=2
EOF
        log_warning "请编辑 $ENV_FILE 配置正确的值"
        log_warning "特别是数据库密码和 SECRET_KEY"

        if [ "$ENVIRONMENT" == "prod" ]; then
            log_error "生产环境必须配置正确的环境变量"
            exit 1
        fi
    fi

    log_info "加载环境配置: $ENV_FILE"
    export $(grep -v '^#' "$ENV_FILE" | xargs)
    log_success "环境配置加载完成"
}

# 替换模板变量
substitute_vars() {
    local input_file=$1
    local output_file=$2

    envsubst < "$input_file" > "$output_file"
}

# 创建命名空间
create_namespace() {
    log_info "创建命名空间..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/namespace.yaml" "$TEMP_FILE"

    if kubectl get namespace "fastapi-template-${ENVIRONMENT}" &> /dev/null; then
        log_info "命名空间已存在: fastapi-template-${ENVIRONMENT}"
    else
        kubectl apply -f "$TEMP_FILE"
        log_success "命名空间创建成功"
    fi

    rm -f "$TEMP_FILE"
}

# 部署 ConfigMap
deploy_configmap() {
    log_info "部署 ConfigMap..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/configmap.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "ConfigMap 部署成功"

    rm -f "$TEMP_FILE"
}

# 部署 Secret
deploy_secret() {
    log_info "部署 Secret..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/secret.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "Secret 部署成功"

    rm -f "$TEMP_FILE"
}

# 部署数据库
deploy_postgres() {
    log_info "部署 PostgreSQL..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/postgres.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "PostgreSQL 部署成功"

    rm -f "$TEMP_FILE"

    # 等待数据库就绪
    log_info "等待 PostgreSQL 就绪..."
    kubectl wait --for=condition=ready pod \
        -l app=postgres \
        -n "fastapi-template-${ENVIRONMENT}" \
        --timeout=300s || log_warning "PostgreSQL 就绪等待超时"
}

# 部署 Redis
deploy_redis() {
    log_info "部署 Redis..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/redis.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "Redis 部署成功"

    rm -f "$TEMP_FILE"

    # 等待 Redis 就绪
    log_info "等待 Redis 就绪..."
    kubectl wait --for=condition=ready pod \
        -l app=redis \
        -n "fastapi-template-${ENVIRONMENT}" \
        --timeout=180s || log_warning "Redis 就绪等待超时"
}

# 部署后端
deploy_backend() {
    log_info "部署后端服务..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/backend.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "后端服务部署成功"

    rm -f "$TEMP_FILE"
}

# 部署前端
deploy_frontend() {
    log_info "部署前端服务..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/frontend.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "前端服务部署成功"

    rm -f "$TEMP_FILE"
}

# 部署 Ingress
deploy_ingress() {
    log_info "部署 Ingress..."

    local TEMP_FILE=$(mktemp)
    substitute_vars "$K8S_DIR/ingress.yaml" "$TEMP_FILE"

    kubectl apply -f "$TEMP_FILE"
    log_success "Ingress 部署成功"

    rm -f "$TEMP_FILE"
}

# 检查部署状态
check_deployment() {
    log_info "检查部署状态..."

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Pods 状态:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    kubectl get pods -n "fastapi-template-${ENVIRONMENT}" -o wide

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Services 状态:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    kubectl get services -n "fastapi-template-${ENVIRONMENT}"

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Ingress 状态:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    kubectl get ingress -n "fastapi-template-${ENVIRONMENT}"

    echo ""
}

# 显示访问信息
show_access_info() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_success "部署完成"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "  🌍 环境:         ${ENVIRONMENT}"
    echo "  📦 版本:         ${VERSION}"
    echo "  🏷️  命名空间:     fastapi-template-${ENVIRONMENT}"
    echo ""
    echo "  访问地址:"
    echo "  - 前端:          http://${DOMAIN}"
    echo "  - API 文档:      http://${DOMAIN}/docs"
    echo "  - 健康检查:      http://${DOMAIN}/api/v1/health/"
    echo ""
    echo "  常用命令:"
    echo "  - 查看 Pods:     kubectl get pods -n fastapi-template-${ENVIRONMENT}"
    echo "  - 查看日志:      kubectl logs -f deployment/backend -n fastapi-template-${ENVIRONMENT}"
    echo "  - 端口转发:      kubectl port-forward svc/backend-service 8000:8000 -n fastapi-template-${ENVIRONMENT}"
    echo "  - 删除部署:      kubectl delete namespace fastapi-template-${ENVIRONMENT}"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
}

# 主函数
main() {
    log_info "FastAPI Template K8s 部署脚本"
    echo ""

    # 检查环境
    check_kubectl

    # 加载配置
    load_env

    # 部署资源
    create_namespace
    deploy_configmap
    deploy_secret
    deploy_postgres
    deploy_redis
    deploy_backend
    deploy_frontend
    deploy_ingress

    # 检查状态
    check_deployment

    # 显示访问信息
    show_access_info
}

# 运行主函数
main
