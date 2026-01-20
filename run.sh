#!/bin/bash
# 代币经济学分析器 - 便捷启动脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查 Docker 是否安装
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker 未安装，请先安装 Docker"
        exit 1
    fi
    print_info "Docker 已安装: $(docker --version)"
}

# 检查 Docker Compose 是否安装
check_docker_compose() {
    if ! command -v docker-compose &> /dev/null; then
        print_warn "Docker Compose 未安装，将使用 docker 命令"
        return 1
    fi
    print_info "Docker Compose 已安装: $(docker-compose --version)"
    return 0
}

# 创建必要的目录
setup_directories() {
    print_info "创建输出目录..."
    mkdir -p output data
    chmod 777 output
}

# 构建镜像
build_image() {
    print_info "构建 Docker 镜像..."
    if check_docker_compose; then
        docker-compose build
    else
        docker build -t tokenomics-analyzer:1.0.0 .
    fi
    print_info "镜像构建完成！"
}

# 运行单项目分析
run_single() {
    print_info "运行单项目分析（示例模式）..."
    if check_docker_compose; then
        docker-compose up tokenomics-analyzer
    else
        docker run --rm \
            -v "$(pwd)/output:/app/output" \
            tokenomics-analyzer:1.0.0
    fi
}

# 运行交互式分析
run_interactive() {
    print_info "运行交互式分析..."
    docker run -it --rm \
        -v "$(pwd)/output:/app/output" \
        tokenomics-analyzer:1.0.0 \
        python tokenomics_analyzer.py --interactive
}

# 运行批量分析
run_batch() {
    local json_file="${1:-example_projects.json}"
    
    if [ ! -f "$json_file" ]; then
        print_error "文件不存在: $json_file"
        exit 1
    fi
    
    # 如果文件在当前目录，复制到 data 目录
    if [ "$(dirname "$json_file")" = "." ]; then
        cp "$json_file" "data/"
        json_file="data/$(basename "$json_file")"
    fi
    
    print_info "运行批量分析: $json_file"
    docker run --rm \
        -v "$(pwd)/output:/app/output" \
        -v "$(pwd)/data:/app/data:ro" \
        tokenomics-analyzer:1.0.0 \
        python batch_analyzer.py "/app/$(basename "$json_file")"
}

# 清理
clean() {
    print_info "清理输出文件..."
    rm -rf output/*
    print_info "清理完成！"
}

# 显示帮助
show_help() {
    cat << EOF
代币经济学分析器 - Docker 启动脚本

用法: $0 [命令] [参数]

命令:
  build              构建 Docker 镜像
  run                运行单项目分析（示例模式）
  interactive        运行交互式分析
  batch [file]       运行批量分析（默认: example_projects.json）
  clean              清理输出文件
  help               显示此帮助信息

示例:
  $0 build                          # 构建镜像
  $0 run                            # 运行示例分析
  $0 interactive                    # 交互式输入
  $0 batch my_projects.json         # 批量分析自定义文件
  $0 clean                          # 清理输出

输出文件位置: ./output/

更多信息请查看 DOCKER.md
EOF
}

# 主函数
main() {
    check_docker
    setup_directories
    
    case "${1:-help}" in
        build)
            build_image
            ;;
        run)
            build_image
            run_single
            ;;
        interactive)
            build_image
            run_interactive
            ;;
        batch)
            build_image
            run_batch "$2"
            ;;
        clean)
            clean
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            print_error "未知命令: $1"
            show_help
            exit 1
            ;;
    esac
}

main "$@"
