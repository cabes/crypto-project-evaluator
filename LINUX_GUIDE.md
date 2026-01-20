# Linux 使用指南

**在 Linux 系统上安装和使用代币经济学分析器的完整指南**

---

## 📋 系统要求

### 支持的发行版

- ✅ Ubuntu 20.04+ / Debian 10+
- ✅ CentOS 8+ / RHEL 8+ / Rocky Linux 8+
- ✅ Fedora 35+
- ✅ Arch Linux / Manjaro
- ✅ 其他主流 Linux 发行版

### 最低配置

- **CPU**: 1 核心
- **内存**: 512 MB
- **磁盘**: 500 MB 可用空间
- **Python**: 3.8+
- **网络**: 互联网连接（用于 API 调用）

---

## 🚀 快速安装（5 分钟）

### 方法 1: 从 GitHub 克隆（推荐）

```bash
# 1. 克隆仓库
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 2. 安装依赖
pip3 install -r requirements.txt

# 3. 测试安装
python3 test_integration.py

# 4. 运行第一个分析
python3 end_to_end_workflow.py
```

### 方法 2: 从压缩包安装

```bash
# 1. 下载并解压
wget https://github.com/cabes/crypto-project-evaluator/archive/main.tar.gz
tar -xzf main.tar.gz
cd crypto-project-evaluator-main

# 2. 安装依赖
pip3 install -r requirements.txt

# 3. 测试安装
python3 test_integration.py
```

---

## 📦 详细安装步骤

### 步骤 1: 安装 Python 3.8+

#### Ubuntu/Debian

```bash
# 更新包列表
sudo apt update

# 安装 Python 3 和 pip
sudo apt install -y python3 python3-pip python3-venv

# 验证安装
python3 --version  # 应显示 3.8 或更高版本
pip3 --version
```

#### CentOS/RHEL/Rocky Linux

```bash
# 安装 Python 3
sudo dnf install -y python3 python3-pip

# 验证安装
python3 --version
pip3 --version
```

#### Fedora

```bash
# 安装 Python 3
sudo dnf install -y python3 python3-pip python3-virtualenv

# 验证安装
python3 --version
pip3 --version
```

#### Arch Linux/Manjaro

```bash
# 安装 Python 3
sudo pacman -S python python-pip

# 验证安装
python --version
pip --version
```

### 步骤 2: 安装 Git（可选）

```bash
# Ubuntu/Debian
sudo apt install -y git

# CentOS/RHEL/Rocky/Fedora
sudo dnf install -y git

# Arch/Manjaro
sudo pacman -S git

# 验证安装
git --version
```

### 步骤 3: 克隆或下载项目

#### 使用 Git（推荐）

```bash
# 克隆仓库
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator
```

#### 手动下载

```bash
# 下载压缩包
wget https://github.com/cabes/crypto-project-evaluator/archive/main.tar.gz

# 解压
tar -xzf main.tar.gz
cd crypto-project-evaluator-main
```

### 步骤 4: 创建虚拟环境（推荐）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 提示符会变成 (venv) user@host:~$
```

**为什么使用虚拟环境？**
- 隔离项目依赖
- 避免与系统 Python 包冲突
- 便于管理和清理

### 步骤 5: 安装依赖包

```bash
# 确保在虚拟环境中（如果使用）
pip3 install -r requirements.txt

# 或者手动安装
pip3 install pandas numpy matplotlib seaborn scikit-learn requests
```

**安装进度**：
```
Collecting pandas...
Collecting numpy...
Collecting matplotlib...
...
Successfully installed pandas-2.0.0 numpy-1.24.0 ...
```

### 步骤 6: 验证安装

```bash
# 运行集成测试
python3 test_integration.py
```

**预期输出**：
```
======================================================================
集成测试：数据收集 -> 格式转换 -> 评估分析
======================================================================
...
🎉 集成测试通过！所有组件协同工作正常。
======================================================================
```

---

## 🔧 配置

### 配置 API Keys（可选）

#### 方法 1: 环境变量

```bash
# 临时设置（当前会话有效）
export COINGECKO_API_KEY="your_api_key_here"

# 永久设置（添加到 ~/.bashrc 或 ~/.zshrc）
echo 'export COINGECKO_API_KEY="your_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```

#### 方法 2: .env 文件

```bash
# 复制示例配置文件
cp .env.example .env

# 编辑配置文件
nano .env  # 或使用 vim, vi, gedit 等编辑器

# 添加您的 API Key
COINGECKO_API_KEY=your_api_key_here
```

### 配置中文字体（用于图表）

工具已内置中文字体支持，但如果遇到中文显示问题：

```bash
# Ubuntu/Debian
sudo apt install -y fonts-noto-cjk

# CentOS/RHEL/Rocky/Fedora
sudo dnf install -y google-noto-sans-cjk-fonts

# Arch/Manjaro
sudo pacman -S noto-fonts-cjk

# 清除 matplotlib 缓存
rm -rf ~/.cache/matplotlib
```

---

## 💻 使用方法

### 基本用法

#### 1. 交互式分析单个项目

```bash
# 激活虚拟环境（如果使用）
source venv/bin/activate

# 运行交互式工作流
python3 end_to_end_workflow.py

# 按提示输入：
# 项目名称 (如: Uniswap): Uniswap
# CoinGecko ID (如: uniswap): uniswap
# DeFiLlama Slug (可选，按Enter跳过): uniswap
```

#### 2. 使用配置文件分析

```bash
# 创建项目配置文件
cat > my_project.json << 'EOF'
{
  "name": "Uniswap",
  "coingecko_id": "uniswap",
  "defillama_slug": "uniswap"
}
EOF

# 运行分析
python3 end_to_end_workflow.py --config my_project.json --output results/

# 查看结果
ls results/
cat results/Uniswap_report.md
```

#### 3. 批量分析多个项目

```bash
# 使用预配置的验证项目列表
python3 end_to_end_workflow.py \
  --config validation_projects.json \
  --output batch_results/

# 查看汇总报告
cat batch_results/batch_analysis_summary.md
```

### 高级用法

#### 使用 Docker（推荐用于生产环境）

```bash
# 构建镜像
docker-compose build

# 运行单项目分析
docker-compose up tokenomics-analyzer

# 运行批量分析
docker-compose --profile batch up tokenomics-batch

# 查看结果
ls output/
```

#### 后台运行（用于长时间批量分析）

```bash
# 使用 nohup 后台运行
nohup python3 end_to_end_workflow.py \
  --config validation_projects.json \
  --output results/ \
  > analysis.log 2>&1 &

# 查看进程
ps aux | grep python3

# 查看实时日志
tail -f analysis.log

# 停止进程
kill <PID>
```

#### 使用 screen 或 tmux（推荐）

```bash
# 安装 screen
sudo apt install -y screen  # Ubuntu/Debian
sudo dnf install -y screen  # CentOS/RHEL/Fedora

# 创建新会话
screen -S tokenomics

# 运行分析
python3 end_to_end_workflow.py --config validation_projects.json

# 分离会话：按 Ctrl+A, 然后按 D

# 重新连接
screen -r tokenomics

# 列出所有会话
screen -ls
```

---

## 📊 输出文件位置

默认输出目录：`output/`

```bash
# 查看输出文件
ls -lh output/

# 输出示例：
# Uniswap_simplified.json      # 简化数据
# Uniswap_full.json            # 完整数据
# Uniswap_report.md            # 分析报告
# Uniswap_analysis.png         # 可视化图表
```

### 查看报告

```bash
# 在终端查看 Markdown 报告
cat output/Uniswap_report.md

# 或使用 less 分页查看
less output/Uniswap_report.md

# 转换为 HTML（需要安装 pandoc）
sudo apt install -y pandoc  # Ubuntu/Debian
pandoc output/Uniswap_report.md -o output/Uniswap_report.html

# 在浏览器中打开
xdg-open output/Uniswap_report.html  # Linux 通用
firefox output/Uniswap_report.html   # Firefox
google-chrome output/Uniswap_report.html  # Chrome
```

### 查看图表

```bash
# 使用默认图片查看器
xdg-open output/Uniswap_analysis.png

# 或使用特定程序
eog output/Uniswap_analysis.png      # GNOME Image Viewer
gwenview output/Uniswap_analysis.png # KDE Gwenview
feh output/Uniswap_analysis.png      # 轻量级查看器
```

---

## 🛠️ 便捷脚本

### 创建快捷命令

```bash
# 创建别名（添加到 ~/.bashrc）
cat >> ~/.bashrc << 'EOF'

# Tokenomics Analyzer 别名
alias ta-activate='cd ~/crypto-project-evaluator && source venv/bin/activate'
alias ta-analyze='python3 end_to_end_workflow.py'
alias ta-test='python3 test_integration.py'
alias ta-results='ls -lh output/ && cat output/batch_analysis_summary.md'

EOF

# 重新加载配置
source ~/.bashrc

# 使用别名
ta-activate
ta-analyze --config my_project.json
```

### 创建启动脚本

```bash
# 创建启动脚本
cat > ~/start_tokenomics_analysis.sh << 'EOF'
#!/bin/bash

# 切换到项目目录
cd ~/crypto-project-evaluator

# 激活虚拟环境
source venv/bin/activate

# 运行分析
python3 end_to_end_workflow.py "$@"

# 退出虚拟环境
deactivate
EOF

# 添加执行权限
chmod +x ~/start_tokenomics_analysis.sh

# 使用脚本
~/start_tokenomics_analysis.sh --config my_project.json
```

---

## 🔍 故障排查

### 问题 1: Python 版本过低

**错误**：
```
SyntaxError: invalid syntax
```

**解决方案**：
```bash
# 检查 Python 版本
python3 --version

# 如果低于 3.8，安装更新版本
sudo apt install -y python3.10 python3.10-venv python3.10-pip

# 使用特定版本
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 问题 2: pip 安装失败

**错误**：
```
error: externally-managed-environment
```

**解决方案**：
```bash
# 使用虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 或使用 --break-system-packages（不推荐）
pip3 install -r requirements.txt --break-system-packages
```

### 问题 3: 缺少依赖库

**错误**：
```
ModuleNotFoundError: No module named 'pandas'
```

**解决方案**：
```bash
# 重新安装依赖
pip3 install -r requirements.txt

# 或手动安装缺失的包
pip3 install pandas numpy matplotlib seaborn scikit-learn requests
```

### 问题 4: 中文字体显示问题

**错误**：图表中的中文显示为方块

**解决方案**：
```bash
# 安装中文字体
sudo apt install -y fonts-noto-cjk

# 清除 matplotlib 缓存
rm -rf ~/.cache/matplotlib

# 重新运行分析
python3 end_to_end_workflow.py --config my_project.json
```

### 问题 5: API 调用失败

**错误**：
```
⚠️  CoinGecko API error: HTTPSConnectionPool...
```

**解决方案**：
```bash
# 检查网络连接
ping api.coingecko.com

# 检查防火墙设置
sudo ufw status

# 设置代理（如果需要）
export HTTP_PROXY=http://proxy.example.com:8080
export HTTPS_PROXY=http://proxy.example.com:8080

# 或在代码中配置代理
# 编辑 free_data_collector.py，添加 proxies 参数
```

### 问题 6: 权限错误

**错误**：
```
PermissionError: [Errno 13] Permission denied: 'output/'
```

**解决方案**：
```bash
# 检查目录权限
ls -ld output/

# 修改权限
chmod 755 output/

# 或更改所有者
sudo chown -R $USER:$USER output/
```

---

## 🚀 性能优化

### 1. 使用缓存加速

```bash
# 数据缓存已自动启用
# 缓存位置：data_cache/

# 清除缓存（如果需要获取最新数据）
rm -rf data_cache/
```

### 2. 批量处理优化

```bash
# 使用 GNU Parallel 并行处理多个项目
sudo apt install -y parallel

# 创建项目列表
cat > projects.txt << 'EOF'
uniswap
aave
chainlink
EOF

# 并行分析
cat projects.txt | parallel -j 4 \
  'python3 analyze_single.py --coingecko-id {}'
```

### 3. 资源限制

```bash
# 限制内存使用
ulimit -v 1048576  # 限制为 1GB

# 限制 CPU 使用
nice -n 19 python3 end_to_end_workflow.py --config batch.json
```

---

## 📅 定时任务

### 使用 cron 定时运行

```bash
# 编辑 crontab
crontab -e

# 添加定时任务（每天凌晨 2 点运行）
0 2 * * * cd ~/crypto-project-evaluator && source venv/bin/activate && python3 end_to_end_workflow.py --config daily_analysis.json --output daily_results/ >> ~/tokenomics_cron.log 2>&1

# 查看 cron 日志
tail -f ~/tokenomics_cron.log
```

### 使用 systemd timer

```bash
# 创建服务文件
sudo nano /etc/systemd/system/tokenomics-analyzer.service

# 添加内容：
[Unit]
Description=Tokenomics Analyzer Service
After=network.target

[Service]
Type=oneshot
User=your_username
WorkingDirectory=/home/your_username/crypto-project-evaluator
ExecStart=/home/your_username/crypto-project-evaluator/venv/bin/python3 end_to_end_workflow.py --config daily_analysis.json
StandardOutput=append:/var/log/tokenomics-analyzer.log
StandardError=append:/var/log/tokenomics-analyzer.log

# 创建 timer 文件
sudo nano /etc/systemd/system/tokenomics-analyzer.timer

# 添加内容：
[Unit]
Description=Run Tokenomics Analyzer Daily

[Timer]
OnCalendar=daily
Persistent=true

[Install]
WantedBy=timers.target

# 启用并启动 timer
sudo systemctl daemon-reload
sudo systemctl enable tokenomics-analyzer.timer
sudo systemctl start tokenomics-analyzer.timer

# 查看状态
sudo systemctl status tokenomics-analyzer.timer
```

---

## 🔒 安全建议

### 1. 保护 API Keys

```bash
# 设置 .env 文件权限
chmod 600 .env

# 确保不提交到 Git
echo ".env" >> .gitignore
```

### 2. 使用只读用户

```bash
# 创建专用用户
sudo useradd -m -s /bin/bash tokenomics

# 切换到该用户
sudo su - tokenomics

# 安装和运行工具
```

### 3. 防火墙配置

```bash
# 仅允许必要的出站连接
sudo ufw allow out 443/tcp  # HTTPS
sudo ufw allow out 80/tcp   # HTTP
sudo ufw enable
```

---

## 📚 更多资源

### 相关文档

- **README.md** - 项目总体介绍
- **INTEGRATION_GUIDE.md** - 集成使用指南
- **DOCKER.md** - Docker 使用指南
- **API_INTEGRATION_GUIDE.md** - API 集成文档

### 获取帮助

```bash
# 查看命令帮助
python3 end_to_end_workflow.py --help

# 运行测试
python3 test_integration.py

# 查看日志
tail -f analysis.log
```

### 社区支持

- **GitHub Issues**: https://github.com/cabes/crypto-project-evaluator/issues
- **文档**: https://github.com/cabes/crypto-project-evaluator

---

## ✅ 快速检查清单

安装完成后，确保：

- [ ] Python 3.8+ 已安装
- [ ] 所有依赖已安装（`pip3 list`）
- [ ] 集成测试通过（`python3 test_integration.py`）
- [ ] 虚拟环境已创建（推荐）
- [ ] API Keys 已配置（可选）
- [ ] 中文字体显示正常
- [ ] 输出目录可写

---

## 🎉 总结

在 Linux 上使用代币经济学分析器非常简单：

```bash
# 1. 克隆项目
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 2. 安装依赖
pip3 install -r requirements.txt

# 3. 运行分析
python3 end_to_end_workflow.py --config my_project.json

# 4. 查看结果
cat output/Project_Name_report.md
```

**立即开始您的第一个分析吧！** 🚀
