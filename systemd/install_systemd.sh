#!/bin/bash

# 安装 systemd 服务和 timer
# 用于定时运行 Tokenomics Analyzer

set -e

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查是否为 root
if [ "$EUID" -ne 0 ]; then
    print_error "请使用 sudo 运行此脚本"
    exit 1
fi

# 获取当前用户和安装路径
CURRENT_USER=${SUDO_USER:-$USER}
INSTALL_PATH=$(cd "$(dirname "$0")/.." && pwd)

print_info "当前用户: $CURRENT_USER"
print_info "安装路径: $INSTALL_PATH"

# 替换服务文件中的占位符
print_info "配置服务文件..."
sed -e "s|%USER%|$CURRENT_USER|g" \
    -e "s|%INSTALL_PATH%|$INSTALL_PATH|g" \
    tokenomics-analyzer.service > /tmp/tokenomics-analyzer.service

# 复制服务文件
print_info "安装 systemd 服务..."
cp /tmp/tokenomics-analyzer.service /etc/systemd/system/
cp tokenomics-analyzer.timer /etc/systemd/system/

# 设置权限
chmod 644 /etc/systemd/system/tokenomics-analyzer.service
chmod 644 /etc/systemd/system/tokenomics-analyzer.timer

# 创建日志文件
print_info "创建日志文件..."
touch /var/log/tokenomics-analyzer.log
chown $CURRENT_USER:$CURRENT_USER /var/log/tokenomics-analyzer.log

# 重新加载 systemd
print_info "重新加载 systemd..."
systemctl daemon-reload

# 启用服务
print_info "启用 timer..."
systemctl enable tokenomics-analyzer.timer
systemctl start tokenomics-analyzer.timer

# 显示状态
echo ""
echo "======================================================================="
echo -e "${GREEN}✅ systemd 服务安装成功！${NC}"
echo "======================================================================="
echo ""
echo "服务状态："
systemctl status tokenomics-analyzer.timer --no-pager
echo ""
echo "常用命令："
echo "  - 查看 timer 状态: sudo systemctl status tokenomics-analyzer.timer"
echo "  - 手动运行一次: sudo systemctl start tokenomics-analyzer.service"
echo "  - 查看日志: sudo tail -f /var/log/tokenomics-analyzer.log"
echo "  - 停止 timer: sudo systemctl stop tokenomics-analyzer.timer"
echo "  - 禁用 timer: sudo systemctl disable tokenomics-analyzer.timer"
echo ""
echo "======================================================================="
