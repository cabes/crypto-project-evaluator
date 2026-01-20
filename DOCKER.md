# Docker 使用指南

本文档介绍如何使用 Docker 运行代币经济学分析器。

---

## 🐳 为什么使用 Docker？

- ✅ **环境一致性** - 无需担心 Python 版本、依赖冲突
- ✅ **快速部署** - 一条命令即可运行
- ✅ **隔离性** - 不影响主机环境
- ✅ **便携性** - 可在任何支持 Docker 的平台运行

---

## 📋 前置要求

确保已安装 Docker 和 Docker Compose：

```bash
# 检查 Docker 版本
docker --version

# 检查 Docker Compose 版本
docker-compose --version
```

如果未安装，请访问 [Docker 官网](https://www.docker.com/get-started) 下载安装。

---

## 🚀 快速开始

### 方法 1: 使用 Docker Compose（推荐）

```bash
# 1. 构建镜像
docker-compose build

# 2. 运行单项目分析（使用示例数据）
docker-compose up tokenomics-analyzer

# 3. 运行批量分析
docker-compose --profile batch up tokenomics-batch
```

### 方法 2: 使用 Docker 命令

```bash
# 1. 构建镜像
docker build -t tokenomics-analyzer:1.0.0 .

# 2. 运行单项目分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0

# 3. 运行批量分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/data:/app/data:ro \
  tokenomics-analyzer:1.0.0 \
  python batch_analyzer.py /app/data/projects.json
```

---

## 📁 目录结构

```
tokenomics_analyzer_skill/
├── Dockerfile              # Docker 镜像定义
├── docker-compose.yml      # Docker Compose 配置
├── requirements.txt        # Python 依赖
├── tokenomics_analyzer.py  # 单项目分析器
├── batch_analyzer.py       # 批量分析器
├── example_projects.json   # 示例数据
├── output/                 # 输出目录（挂载）
│   ├── *.md               # 生成的报告
│   ├── *.png              # 生成的图表
│   └── *.csv              # 导出的数据
└── data/                   # 自定义数据目录（挂载）
    └── projects.json      # 您的项目数据
```

---

## 💡 使用场景

### 场景 1: 分析单个项目（交互模式）

```bash
# 运行交互式输入
docker run -it --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0 \
  python tokenomics_analyzer.py --interactive
```

按照提示输入项目数据，结果将保存到 `output/` 目录。

### 场景 2: 批量分析多个项目

```bash
# 1. 准备项目数据文件
mkdir -p data
cp my_projects.json data/projects.json

# 2. 运行批量分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/data:/app/data:ro \
  tokenomics-analyzer:1.0.0 \
  python batch_analyzer.py /app/data/projects.json

# 3. 查看结果
ls output/
# comparison_report.md
# comparison_chart.png
# batch_results.csv
```

### 场景 3: 使用自定义 Python 脚本

```bash
# 1. 创建自定义脚本
cat > data/my_analysis.py << 'EOF'
from tokenomics_analyzer import TokenomicsAnalyzer

data = {
    'utility_strength': 9,
    'usage_frequency': 8,
    # ... 其他指标
}

analyzer = TokenomicsAnalyzer()
result = analyzer.analyze(data)
print(f"总分: {result['total_score']:.2f}")
analyzer.generate_report("My Project", "/app/output/my_report.md")
EOF

# 2. 运行自定义脚本
docker run --rm \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/data:/app/data:ro \
  tokenomics-analyzer:1.0.0 \
  python /app/data/my_analysis.py
```

---

## 🔧 高级配置

### 自定义镜像标签

```bash
# 构建带自定义标签的镜像
docker build -t my-tokenomics-analyzer:latest .

# 运行
docker run --rm my-tokenomics-analyzer:latest
```

### 持久化输出

```bash
# 创建命名卷
docker volume create tokenomics-output

# 使用命名卷
docker run --rm \
  -v tokenomics-output:/app/output \
  tokenomics-analyzer:1.0.0
```

### 在后台运行

```bash
# 使用 Docker Compose 后台运行
docker-compose up -d tokenomics-analyzer

# 查看日志
docker-compose logs -f tokenomics-analyzer

# 停止
docker-compose down
```

### 资源限制

```bash
# 限制内存和 CPU
docker run --rm \
  --memory="512m" \
  --cpus="1.0" \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0
```

---

## 🐛 故障排查

### 问题 1: 权限错误

**症状**: 无法写入 `output/` 目录

**解决方案**:
```bash
# 确保 output 目录有写权限
mkdir -p output
chmod 777 output
```

### 问题 2: 中文字体显示问题

**症状**: 图表中中文显示为方块

**解决方案**: Dockerfile 已包含中文字体安装，如果仍有问题，重新构建镜像：
```bash
docker-compose build --no-cache
```

### 问题 3: 镜像构建失败

**症状**: 依赖安装失败

**解决方案**:
```bash
# 清理 Docker 缓存
docker system prune -a

# 重新构建
docker-compose build --no-cache
```

### 问题 4: 找不到数据文件

**症状**: `FileNotFoundError: projects.json`

**解决方案**: 确保数据文件路径正确：
```bash
# 检查挂载路径
docker run --rm \
  -v $(pwd)/data:/app/data:ro \
  tokenomics-analyzer:1.0.0 \
  ls -la /app/data
```

---

## 📊 输出文件

所有生成的文件都会保存到 `output/` 目录：

| 文件 | 描述 |
|---|---|
| `tokenomics_report.md` | 单项目详细分析报告 |
| `tokenomics_analysis.png` | 单项目可视化图表 |
| `comparison_report.md` | 批量对比分析报告 |
| `comparison_chart.png` | 批量对比可视化 |
| `batch_results.csv` | 批量分析结果数据表 |

---

## 🔄 更新镜像

当 Skill 代码更新时：

```bash
# 1. 拉取最新代码
git pull  # 或手动更新文件

# 2. 重新构建镜像
docker-compose build --no-cache

# 3. 运行新版本
docker-compose up tokenomics-analyzer
```

---

## 🌐 集成到 CI/CD

### GitHub Actions 示例

```yaml
name: Analyze Projects

on:
  schedule:
    - cron: '0 0 * * *'  # 每天运行
  workflow_dispatch:

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker image
        run: docker build -t tokenomics-analyzer .
      
      - name: Run analysis
        run: |
          docker run --rm \
            -v ${{ github.workspace }}/output:/app/output \
            -v ${{ github.workspace }}/data:/app/data:ro \
            tokenomics-analyzer \
            python batch_analyzer.py /app/data/projects.json
      
      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: analysis-results
          path: output/
```

---

## 🔐 安全建议

1. **不要在镜像中包含敏感数据** - 使用环境变量或挂载卷传递
2. **使用只读挂载** - 对于输入数据使用 `:ro` 标志
3. **定期更新基础镜像** - 保持 Python 和依赖的最新版本
4. **扫描镜像漏洞** - 使用 `docker scan tokenomics-analyzer:1.0.0`

---

## 📦 分发镜像

### 保存镜像为文件

```bash
# 导出镜像
docker save tokenomics-analyzer:1.0.0 | gzip > tokenomics-analyzer.tar.gz

# 在其他机器上加载
gunzip -c tokenomics-analyzer.tar.gz | docker load
```

### 推送到 Docker Hub

```bash
# 登录 Docker Hub
docker login

# 标记镜像
docker tag tokenomics-analyzer:1.0.0 yourusername/tokenomics-analyzer:1.0.0

# 推送
docker push yourusername/tokenomics-analyzer:1.0.0
```

---

## 💻 Windows 用户注意事项

在 Windows 上使用时，路径格式略有不同：

```powershell
# PowerShell
docker run --rm `
  -v ${PWD}/output:/app/output `
  tokenomics-analyzer:1.0.0

# CMD
docker run --rm ^
  -v %cd%/output:/app/output ^
  tokenomics-analyzer:1.0.0
```

---

## 🤝 获取帮助

如有问题，请：
1. 查看 [README.md](README.md) 了解功能详情
2. 查看 [QUICKSTART.md](QUICKSTART.md) 了解基本用法
3. 检查 Docker 日志：`docker-compose logs`

---

**提示**: Docker 方式运行的优势在于环境隔离和便携性，但如果需要频繁修改代码或交互式调试，建议直接在本地 Python 环境中运行。
