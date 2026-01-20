#!/bin/bash

# 中文字体修复脚本
# 适用于 Ubuntu/Debian/CentOS/RHEL/Fedora

set -e

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

echo "======================================================================="
echo "中文字体修复脚本"
echo "======================================================================="
echo ""

# 检测操作系统
if [ -f /etc/os-release ]; then
    . /etc/os-release
    OS=$ID
else
    print_warning "无法检测操作系统，假设为 Ubuntu/Debian"
    OS="ubuntu"
fi

print_info "检测到操作系统: $OS"

# 安装中文字体
print_info "安装中文字体..."

case $OS in
    ubuntu|debian)
        sudo apt update
        sudo apt install -y fonts-noto-cjk fonts-wqy-zenhei fonts-wqy-microhei
        ;;
    centos|rhel|rocky|almalinux)
        sudo dnf install -y google-noto-sans-cjk-fonts wqy-zenhei-fonts
        ;;
    fedora)
        sudo dnf install -y google-noto-sans-cjk-fonts google-noto-serif-cjk-fonts wqy-zenhei-fonts
        ;;
    arch|manjaro)
        sudo pacman -S --noconfirm noto-fonts-cjk wqy-zenhei
        ;;
    *)
        print_warning "不支持的操作系统: $OS"
        print_info "请手动安装中文字体"
        exit 1
        ;;
esac

print_success "中文字体安装完成"

# 清除 matplotlib 字体缓存
print_info "清除 matplotlib 字体缓存..."
rm -rf ~/.cache/matplotlib
rm -rf ~/.matplotlib

print_success "字体缓存已清除"

# 更新字体缓存
print_info "更新系统字体缓存..."
fc-cache -fv > /dev/null 2>&1

print_success "系统字体缓存已更新"

# 验证字体安装
print_info "验证中文字体..."
if fc-list :lang=zh | grep -q "Noto"; then
    print_success "Noto Sans CJK 字体已安装"
elif fc-list :lang=zh | grep -q "WenQuanYi"; then
    print_success "文泉驿字体已安装"
else
    print_warning "未检测到中文字体，但可能已安装"
fi

echo ""
echo "======================================================================="
echo -e "${GREEN}✅ 字体修复完成！${NC}"
echo "======================================================================="
echo ""
echo "下一步："
echo "  1. 重新运行您的分析脚本"
echo "  2. 图表中的中文应该能正常显示了"
echo ""
echo "如果问题仍然存在："
echo "  - 确保以 root 或 sudo 权限运行此脚本"
echo "  - 重启终端或重新登录"
echo "  - 检查 /usr/share/fonts/ 目录中是否有中文字体"
echo ""
echo "======================================================================="
