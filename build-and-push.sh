#!/bin/bash

###############################################################################
# FastAPI Template - 镜像构建和推送脚本
# 功能: 构建前后端 Docker 镜像并推送到本地镜像仓库
# 使用: ./build-and-push.sh [version]
# 示例: ./build-and-push.sh v1.0.0
###############################################################################

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 配置
REGISTRY_HOST=${REGISTRY_HOST:-"localhost:5000"}
REGISTRY_CACHE=${REGISTRY_CACHE:-"localhost:5001"}
PROJECT_NAME=${PROJECT_NAME:-"fastapi-template"}
BUILD_PLATFORMS=${BUILD_PLATFORMS:-"linux/amd64,linux/arm64"}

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
    echo "使用方法: $0 [version] [options]"
    echo ""
    echo "选项:"
    echo "  version                版本号，如 v1.0.0 (可选，默认使用 git commit sha)"
    echo "  --backend-only         仅构建后端镜像"
    echo "  --frontend-only        仅构建前端镜像"
    echo "  --no-cache             不使用缓存构建"
    echo "  --push                 构建后推送到镜像仓库"
    echo "  --platforms            指定构建平台 (默认: linux/amd64,linux/arm64)"
    echo "  -h, --help             显示帮助信息"
    echo ""
    echo "环境变量:"
    echo "  REGISTRY_HOST          镜像仓库地址 (默认: localhost:5000)"
    echo "  REGISTRY_CACHE         基础镜像缓存地址 (默认: localhost:5001)"
    echo "  PROJECT_NAME           项目名称 (默认: fastapi-template)"
    echo ""
    echo "示例:"
    echo "  $0 v1.0.0 --push                      # 构建并推送版本 v1.0.0"
    echo "  $0 --backend-only --push              # 仅构建并推送后端"
    echo "  $0 --no-cache                         # 不使用缓存构建"
    echo ""
}

# 解析参数
VERSION=""
BUILD_BACKEND=true
BUILD_FRONTEND=true
USE_CACHE=true
PUSH_IMAGE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_usage
            exit 0
            ;;
        --backend-only)
            BUILD_FRONTEND=false
            shift
            ;;
        --frontend-only)
            BUILD_BACKEND=false
            shift
            ;;
        --no-cache)
            USE_CACHE=false
            shift
            ;;
        --push)
            PUSH_IMAGE=true
            shift
            ;;
        --platforms)
            BUILD_PLATFORMS="$2"
            shift 2
            ;;
        *)
            if [ -z "$VERSION" ]; then
                VERSION=$1
            else
                log_error "未知参数: $1"
                show_usage
                exit 1
            fi
            shift
            ;;
    esac
done

# 获取版本信息
get_version() {
    if [ -n "$VERSION" ]; then
        echo "$VERSION"
        return
    fi

    # 尝试从 git 获取版本
    if git rev-parse --git-dir > /dev/null 2>&1; then
        GIT_SHA=$(git rev-parse --short HEAD)
        GIT_BRANCH=$(git rev-parse --abbrev-ref HEAD)

        # 检查是否在 tag 上
        GIT_TAG=$(git describe --exact-match --tags 2>/dev/null || echo "")

        if [ -n "$GIT_TAG" ]; then
            echo "$GIT_TAG"
        else
            echo "${GIT_BRANCH}-${GIT_SHA}"
        fi
    else
        echo "dev-$(date +%Y%m%d%H%M%S)"
    fi
}

# 检查 Docker
check_docker() {
    if ! command -v docker &> /dev/null; then
        log_error "Docker 未安装"
        exit 1
    fi

    # 检查 Docker daemon 是否运行
    if ! docker info > /dev/null 2>&1; then
        log_error "Docker daemon 未运行"
        exit 1
    fi

    # 检查 BuildKit
    if [ -z "${DOCKER_BUILDKIT}" ]; then
        export DOCKER_BUILDKIT=1
        log_info "启用 Docker BuildKit"
    fi

    log_success "Docker 检查通过"
}

# 检查镜像仓库
check_registry() {
    log_info "检查镜像仓库连接..."

    if ! curl -s http://${REGISTRY_HOST}/v2/ > /dev/null 2>&1; then
        log_warning "无法连接到镜像仓库: ${REGISTRY_HOST}"
        log_warning "请确保镜像仓库正在运行"

        if [ "$PUSH_IMAGE" = true ]; then
            log_error "推送镜像需要镜像仓库运行"
            exit 1
        fi
    else
        log_success "镜像仓库连接正常: ${REGISTRY_HOST}"
    fi
}

# 构建后端镜像
build_backend() {
    log_info "构建后端镜像..."

    cd backend

    local IMAGE_NAME="${REGISTRY_HOST}/${PROJECT_NAME}-backend"
    local BUILD_ARGS=""

    # 缓存选项
    if [ "$USE_CACHE" = true ]; then
        BUILD_ARGS="$BUILD_ARGS --cache-from type=registry,ref=${IMAGE_NAME}:latest"
    else
        BUILD_ARGS="$BUILD_ARGS --no-cache"
    fi

    # 构建参数
    BUILD_ARGS="$BUILD_ARGS --build-arg BUILDKIT_INLINE_CACHE=1"
    BUILD_ARGS="$BUILD_ARGS --build-arg REGISTRY_CACHE=${REGISTRY_CACHE}"
    BUILD_ARGS="$BUILD_ARGS --build-arg VERSION=${VERSION}"
    BUILD_ARGS="$BUILD_ARGS --build-arg BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ')"

    # 构建镜像
    log_info "镜像名称: ${IMAGE_NAME}:${VERSION}"

    docker build \
        -f Dockerfile.prod \
        -t ${IMAGE_NAME}:${VERSION} \
        -t ${IMAGE_NAME}:latest \
        ${BUILD_ARGS} \
        .

    log_success "后端镜像构建完成"

    cd ..
}

# 构建前端镜像
build_frontend() {
    log_info "构建前端镜像..."

    cd frontend

    local IMAGE_NAME="${REGISTRY_HOST}/${PROJECT_NAME}-frontend"
    local BUILD_ARGS=""

    # 缓存选项
    if [ "$USE_CACHE" = true ]; then
        BUILD_ARGS="$BUILD_ARGS --cache-from type=registry,ref=${IMAGE_NAME}:latest"
    else
        BUILD_ARGS="$BUILD_ARGS --no-cache"
    fi

    # 构建参数
    BUILD_ARGS="$BUILD_ARGS --build-arg BUILDKIT_INLINE_CACHE=1"
    BUILD_ARGS="$BUILD_ARGS --build-arg REGISTRY_CACHE=${REGISTRY_CACHE}"
    BUILD_ARGS="$BUILD_ARGS --build-arg VERSION=${VERSION}"
    BUILD_ARGS="$BUILD_ARGS --build-arg BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ')"

    # 构建镜像
    log_info "镜像名称: ${IMAGE_NAME}:${VERSION}"

    docker build \
        -f Dockerfile \
        -t ${IMAGE_NAME}:${VERSION} \
        -t ${IMAGE_NAME}:latest \
        ${BUILD_ARGS} \
        .

    log_success "前端镜像构建完成"

    cd ..
}

# 推送镜像
push_images() {
    log_info "推送镜像到仓库..."

    if [ "$BUILD_BACKEND" = true ]; then
        local BACKEND_IMAGE="${REGISTRY_HOST}/${PROJECT_NAME}-backend"
        log_info "推送后端镜像: ${BACKEND_IMAGE}:${VERSION}"
        docker push ${BACKEND_IMAGE}:${VERSION}
        docker push ${BACKEND_IMAGE}:latest
        log_success "后端镜像推送完成"
    fi

    if [ "$BUILD_FRONTEND" = true ]; then
        local FRONTEND_IMAGE="${REGISTRY_HOST}/${PROJECT_NAME}-frontend"
        log_info "推送前端镜像: ${FRONTEND_IMAGE}:${VERSION}"
        docker push ${FRONTEND_IMAGE}:${VERSION}
        docker push ${FRONTEND_IMAGE}:latest
        log_success "前端镜像推送完成"
    fi
}

# 显示镜像信息
show_image_info() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_success "镜像构建完成"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "  📦 版本: ${VERSION}"
    echo ""

    if [ "$BUILD_BACKEND" = true ]; then
        echo "  🔧 后端镜像:"
        echo "     ${REGISTRY_HOST}/${PROJECT_NAME}-backend:${VERSION}"
        echo "     ${REGISTRY_HOST}/${PROJECT_NAME}-backend:latest"
        echo ""
    fi

    if [ "$BUILD_FRONTEND" = true ]; then
        echo "  🌐 前端镜像:"
        echo "     ${REGISTRY_HOST}/${PROJECT_NAME}-frontend:${VERSION}"
        echo "     ${REGISTRY_HOST}/${PROJECT_NAME}-frontend:latest"
        echo ""
    fi

    if [ "$PUSH_IMAGE" = true ]; then
        echo "  ✅ 镜像已推送到: ${REGISTRY_HOST}"
    else
        echo "  💡 运行 '$0 ${VERSION} --push' 推送镜像"
    fi

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
}

# 主函数
main() {
    log_info "FastAPI Template 镜像构建脚本"
    echo ""

    # 获取版本
    VERSION=$(get_version)
    log_info "构建版本: ${VERSION}"

    # 检查环境
    check_docker
    check_registry

    # 构建镜像
    if [ "$BUILD_BACKEND" = true ]; then
        build_backend
    fi

    if [ "$BUILD_FRONTEND" = true ]; then
        build_frontend
    fi

    # 推送镜像
    if [ "$PUSH_IMAGE" = true ]; then
        push_images
    fi

    # 显示信息
    show_image_info
}

# 运行主函数
main
