#!/bin/bash

# Tokenomics Analyzer - Linux 快速安装脚本
# 适用于 Ubuntu/Debian/CentOS/RHEL/Fedora/Arch Linux

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检测操作系统
detect_os() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        OS=$ID
        VER=$VERSION_ID
    else
        print_error "无法检测操作系统"
        exit 1
    fi
    
    print_info "检测到操作系统: $OS $VER"
}

# 检查 Python 版本
check_python() {
    print_info "检查 Python 版本..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | awk '{print $2}')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -ge 3 ] && [ "$PYTHON_MINOR" -ge 8 ]; then
            print_success "Python $PYTHON_VERSION 已安装"
            return 0
        else
            print_warning "Python 版本过低 ($PYTHON_VERSION)，需要 3.8+"
            return 1
        fi
    else
        print_warning "未检测到 Python 3"
        return 1
    fi
}

# 安装 Python
install_python() {
    print_info "安装 Python 3..."
    
    case $OS in
        ubuntu|debian)
            sudo apt update
            sudo apt install -y python3 python3-pip python3-venv
            ;;
        centos|rhel|rocky|almalinux)
            sudo dnf install -y python3 python3-pip
            ;;
        fedora)
            sudo dnf install -y python3 python3-pip python3-virtualenv
            ;;
        arch|manjaro)
            sudo pacman -S --noconfirm python python-pip
            ;;
        *)
            print_error "不支持的操作系统: $OS"
            print_info "请手动安装 Python 3.8+ 和 pip"
            exit 1
            ;;
    esac
    
    if check_python; then
        print_success "Python 安装成功"
    else
        print_error "Python 安装失败"
        exit 1
    fi
}

# 创建虚拟环境
create_venv() {
    print_info "创建 Python 虚拟环境..."
    
    if [ -d "venv" ]; then
        print_warning "虚拟环境已存在，跳过创建"
    else
        python3 -m venv venv
        print_success "虚拟环境创建成功"
    fi
}

# 激活虚拟环境并安装依赖
install_dependencies() {
    print_info "安装 Python 依赖包..."
    
    # 激活虚拟环境
    source venv/bin/activate
    
    # 升级 pip
    pip install --upgrade pip
    
    # 安装依赖
    if [ -f "requirements.txt" ]; then
        pip install -r requirements.txt
        print_success "依赖包安装成功"
    else
        print_warning "requirements.txt 不存在，手动安装依赖"
        pip install pandas numpy matplotlib seaborn scikit-learn requests
    fi
    
    # 退出虚拟环境
    deactivate
}

# 安装中文字体
install_fonts() {
    print_info "安装中文字体..."
    
    case $OS in
        ubuntu|debian)
            sudo apt install -y fonts-noto-cjk || print_warning "字体安装失败，图表可能无法显示中文"
            ;;
        centos|rhel|rocky|almalinux|fedora)
            sudo dnf install -y google-noto-sans-cjk-fonts || print_warning "字体安装失败，图表可能无法显示中文"
            ;;
        arch|manjaro)
            sudo pacman -S --noconfirm noto-fonts-cjk || print_warning "字体安装失败，图表可能无法显示中文"
            ;;
        *)
            print_warning "跳过字体安装，请手动安装中文字体"
            ;;
    esac
    
    # 清除 matplotlib 缓存
    rm -rf ~/.cache/matplotlib 2>/dev/null || true
    
    print_success "字体配置完成"
}

# 创建输出目录
create_directories() {
    print_info "创建输出目录..."
    
    mkdir -p output
    mkdir -p data_cache
    
    print_success "目录创建成功"
}

# 运行测试
run_test() {
    print_info "运行集成测试..."
    
    source venv/bin/activate
    
    if python3 test_integration.py; then
        print_success "集成测试通过！"
    else
        print_error "集成测试失败"
        print_info "请检查错误信息并重新运行安装脚本"
        deactivate
        exit 1
    fi
    
    deactivate
}

# 创建便捷脚本
create_shortcuts() {
    print_info "创建便捷脚本..."
    
    # 创建启动脚本
    cat > run_analysis.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
python3 end_to_end_workflow.py "$@"
deactivate
EOF
    
    chmod +x run_analysis.sh
    
    print_success "便捷脚本创建成功"
    print_info "使用 ./run_analysis.sh 快速运行分析"
}

# 显示安装总结
show_summary() {
    echo ""
    echo "======================================================================="
    echo -e "${GREEN}🎉 安装完成！${NC}"
    echo "======================================================================="
    echo ""
    echo "快速开始："
    echo ""
    echo "  1. 激活虚拟环境："
    echo "     source venv/bin/activate"
    echo ""
    echo "  2. 运行交互式分析："
    echo "     python3 end_to_end_workflow.py"
    echo ""
    echo "  3. 或使用配置文件："
    echo "     python3 end_to_end_workflow.py --config my_project.json"
    echo ""
    echo "  4. 或使用便捷脚本："
    echo "     ./run_analysis.sh --config my_project.json"
    echo ""
    echo "  5. 查看结果："
    echo "     cat output/Project_Name_report.md"
    echo ""
    echo "更多信息请查看："
    echo "  - README.md - 项目介绍"
    echo "  - LINUX_GUIDE.md - Linux 详细使用指南"
    echo "  - INTEGRATION_GUIDE.md - 集成使用指南"
    echo ""
    echo "======================================================================="
}

# 主函数
main() {
    echo "======================================================================="
    echo "Tokenomics Analyzer - Linux 自动安装脚本"
    echo "======================================================================="
    echo ""
    
    # 检测操作系统
    detect_os
    
    # 检查并安装 Python
    if ! check_python; then
        read -p "是否安装 Python 3? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            install_python
        else
            print_error "需要 Python 3.8+ 才能继续"
            exit 1
        fi
    fi
    
    # 创建虚拟环境
    create_venv
    
    # 安装依赖
    install_dependencies
    
    # 安装字体
    read -p "是否安装中文字体? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        install_fonts
    fi
    
    # 创建目录
    create_directories
    
    # 运行测试
    read -p "是否运行集成测试? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        run_test
    fi
    
    # 创建便捷脚本
    create_shortcuts
    
    # 显示总结
    show_summary
}

# 运行主函数
main
