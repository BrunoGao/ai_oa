#!/bin/bash

###############################################################################
# FastAPI Template - Kubernetes 部署脚本
# 功能: 部署应用到 Kubernetes 集群
# 使用: ./deploy_k8s.sh
# 示例: export $(grep -v '^#' .env.k8s | xargs) && ./deploy_k8s.sh
###############################################################################

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 默认配置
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
    echo "使用方法: $0"
    echo ""
    echo "配置文件: .env.k8s"
    echo ""
    echo "部署步骤:"
    echo "  1. 编辑 .env.k8s 配置文件，设置环境变量"
    echo "  2. 运行部署脚本: $0"
    echo ""
    echo "示例:"
    echo "  export \$(grep -v '^#' .env.k8s | xargs)"
    echo "  ./deploy_k8s.sh"
    echo ""
    echo "环境变量说明:"
    echo "  NAMESPACE          - Kubernetes 命名空间"
    echo "  VERSION            - 镜像版本号"
    echo "  REGISTRY_HOST      - 镜像仓库地址"
    echo "  BACKEND_PORT       - 后端 NodePort 端口"
    echo "  FRONTEND_PORT      - 前端 NodePort 端口"
    echo ""
}

# 检查参数
if [ "$1" == "-h" ] || [ "$1" == "--help" ]; then
    show_usage
    exit 0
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
    local ENV_FILE=".env.k8s"

    if [ ! -f "$ENV_FILE" ]; then
        log_error "环境配置文件不存在: $ENV_FILE"
        log_info "请先创建 .env.k8s 配置文件"
        exit 1
    fi

    log_info "加载环境配置: $ENV_FILE"
    set -a
    source "$ENV_FILE"
    set +a

    # 设置默认值
    export NAMESPACE=${NAMESPACE:-fastapi}
    export VERSION=${VERSION:-latest}
    export ENVIRONMENT=${ENVIRONMENT:-development}

    log_success "环境配置加载完成"
    log_info "命名空间: $NAMESPACE"
    log_info "环境: $ENVIRONMENT"
    log_info "版本: $VERSION"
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

    if kubectl get namespace "$NAMESPACE" &> /dev/null; then
        log_info "命名空间已存在: $NAMESPACE"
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
        -n "$NAMESPACE" \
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
        -n "$NAMESPACE" \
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
    kubectl get pods -n "$NAMESPACE" -o wide

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Services 状态:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    kubectl get services -n "$NAMESPACE"

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_info "Ingress 状态:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    kubectl get ingress -n "$NAMESPACE"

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
    echo "  🏷️  命名空间:     ${NAMESPACE}"
    echo ""
    echo "  访问地址 (NodePort):"
    echo "  - 后端 API:      http://localhost:${BACKEND_PORT}"
    echo "  - 前端应用:      http://localhost:${FRONTEND_PORT}"
    echo "  - API 文档:      http://localhost:${BACKEND_PORT}/docs"
    echo "  - 健康检查:      http://localhost:${BACKEND_PORT}/api/v1/health/"
    echo ""
    echo "  访问地址 (Ingress):"
    echo "  - 前端应用:      http://${INGRESS_HOST}"
    echo "  - API 文档:      http://${INGRESS_HOST}/api/docs"
    echo ""
    echo "  常用命令:"
    echo "  - 查看 Pods:     kubectl get pods -n ${NAMESPACE}"
    echo "  - 查看日志:      kubectl logs -f deployment/backend -n ${NAMESPACE}"
    echo "  - 端口转发:      kubectl port-forward svc/backend-service 8000:8000 -n ${NAMESPACE}"
    echo "  - 删除部署:      kubectl delete namespace ${NAMESPACE}"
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
