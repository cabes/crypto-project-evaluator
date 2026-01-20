# Docker 配置测试指南

本文档提供了完整的测试步骤，用于验证 Docker 配置的正确性。

---

## ✅ 测试清单

### 1. 环境检查

```bash
# 检查 Docker 版本（需要 20.10+）
docker --version

# 检查 Docker Compose 版本（需要 2.0+）
docker-compose --version

# 检查 Docker 是否运行
docker ps
```

### 2. 镜像构建测试

```bash
# 进入项目目录
cd tokenomics_analyzer_skill

# 测试 Dockerfile 语法
docker build --dry-run -t tokenomics-analyzer:test .

# 构建镜像（约需 2-3 分钟）
docker build -t tokenomics-analyzer:1.0.0 .

# 验证镜像是否创建成功
docker images | grep tokenomics-analyzer

# 检查镜像大小（预期约 500-800MB）
docker images tokenomics-analyzer:1.0.0 --format "{{.Size}}"
```

**预期输出**:
```
REPOSITORY              TAG       IMAGE ID       CREATED         SIZE
tokenomics-analyzer     1.0.0     abc123def456   2 minutes ago   650MB
```

### 3. 单项目分析测试

```bash
# 创建输出目录
mkdir -p output

# 运行示例分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0

# 验证输出文件
ls -lh output/
```

**预期输出文件**:
- `tokenomics_report.md` - 详细报告
- `tokenomics_analysis.png` - 可视化图表

**验证内容**:
```bash
# 检查报告是否包含关键信息
grep "总分" output/tokenomics_report.md
grep "评级" output/tokenomics_report.md

# 检查图表文件大小（应该 > 50KB）
ls -lh output/tokenomics_analysis.png
```

### 4. 交互式模式测试

```bash
# 运行交互式分析
docker run -it --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0 \
  python tokenomics_analyzer.py --interactive
```

**测试步骤**:
1. 输入项目名称：`Test Project`
2. 按提示输入各项指标（可以全部输入 5）
3. 验证是否生成报告

### 5. 批量分析测试

```bash
# 使用示例数据运行批量分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0 \
  python batch_analyzer.py example_projects.json

# 验证输出文件
ls -lh output/
```

**预期输出文件**:
- `comparison_report.md` - 对比报告
- `comparison_chart.png` - 对比图表
- `batch_results.csv` - 结果数据表

**验证内容**:
```bash
# 检查 CSV 文件行数（应该有 6 行：1 行表头 + 5 个项目）
wc -l output/batch_results.csv

# 检查报告中的项目数量
grep "分析项目数" output/comparison_report.md
```

### 6. 自定义数据测试

```bash
# 创建测试数据文件
mkdir -p data
cat > data/test_projects.json << 'EOF'
{
    "projects": [
        {
            "name": "Test Project A",
            "data": {
                "utility_strength": 8,
                "usage_frequency": 7,
                "substitutability_risk": 8,
                "staking_ratio": 40,
                "avg_holding_period": 7,
                "lockup_mechanism": 8,
                "token_velocity": 8,
                "value_capture_mechanism": 8,
                "revenue_tokenization_rate": 50,
                "fee_burn_rate": 30,
                "staking_yield": 6,
                "inflation_rate": 2,
                "supply_concentration": 35,
                "vesting_schedule": 8,
                "burn_mint_equilibrium": 1.2,
                "governance_participation": 15,
                "governance_economics_alignment": 7,
                "governance_decentralization": 8,
                "dau_growth_rate": 20,
                "tvl_growth_rate": 25,
                "developer_activity": 8,
                "ecosystem_size": 7,
                "liquidity_depth": 8,
                "price_volatility": 8,
                "market_cap_rank": 30
            }
        }
    ]
}
EOF

# 运行分析
docker run --rm \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/data:/app/data:ro \
  tokenomics-analyzer:1.0.0 \
  python batch_analyzer.py /app/data/test_projects.json

# 验证结果
cat output/comparison_report.md
```

### 7. Docker Compose 测试

```bash
# 使用 Docker Compose 构建
docker-compose build

# 运行单项目分析
docker-compose up tokenomics-analyzer

# 运行批量分析
docker-compose --profile batch up tokenomics-batch

# 清理
docker-compose down
```

### 8. 启动脚本测试

```bash
# 测试 Linux/Mac 脚本
./run.sh help
./run.sh build
./run.sh run
./run.sh batch example_projects.json
./run.sh clean

# 测试 Windows 脚本（在 Windows 上）
run.bat help
run.bat build
run.bat run
run.bat batch example_projects.json
run.bat clean
```

---

## 🔍 故障排查

### 问题 1: 镜像构建失败

**可能原因**:
- 网络问题导致依赖下载失败
- Docker 磁盘空间不足

**解决方案**:
```bash
# 清理 Docker 缓存
docker system prune -a

# 检查磁盘空间
df -h

# 使用国内镜像源（如果在中国）
# 编辑 /etc/docker/daemon.json 添加：
{
  "registry-mirrors": ["https://docker.mirrors.ustc.edu.cn"]
}
```

### 问题 2: 容器运行失败

**可能原因**:
- 挂载路径错误
- 权限问题

**解决方案**:
```bash
# 检查容器日志
docker logs <container_id>

# 确保输出目录有写权限
chmod 777 output

# 使用绝对路径
docker run --rm \
  -v /absolute/path/to/output:/app/output \
  tokenomics-analyzer:1.0.0
```

### 问题 3: 中文显示问题

**验证字体安装**:
```bash
# 进入容器检查
docker run -it --rm tokenomics-analyzer:1.0.0 bash

# 在容器内检查字体
fc-list | grep -i noto
```

### 问题 4: 输出文件为空

**可能原因**:
- 数据格式错误
- 路径挂载错误

**解决方案**:
```bash
# 检查容器内的文件
docker run --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0 \
  ls -la /app/output

# 查看容器日志
docker run --rm \
  -v $(pwd)/output:/app/output \
  tokenomics-analyzer:1.0.0 2>&1 | tee docker.log
```

---

## 📊 性能基准

在标准配置下（2 CPU, 4GB RAM）：

| 操作 | 预期时间 |
|---|---|
| 镜像构建 | 2-3 分钟 |
| 单项目分析 | 5-10 秒 |
| 批量分析（5个项目） | 15-30 秒 |
| 批量分析（50个项目） | 2-3 分钟 |

---

## ✅ 验证清单

完成以下所有测试后，Docker 配置即可投入使用：

- [ ] Docker 和 Docker Compose 已安装
- [ ] 镜像构建成功
- [ ] 单项目分析运行正常
- [ ] 交互式模式可用
- [ ] 批量分析运行正常
- [ ] 自定义数据分析成功
- [ ] Docker Compose 配置正常
- [ ] 启动脚本可用
- [ ] 输出文件完整且正确
- [ ] 中文字体显示正常

---

## 📝 测试报告模板

```markdown
# Docker 配置测试报告

**测试日期**: YYYY-MM-DD
**测试环境**: 
- OS: Ubuntu 22.04 / macOS 13 / Windows 11
- Docker: 24.0.0
- Docker Compose: 2.20.0

## 测试结果

| 测试项 | 状态 | 备注 |
|---|---|---|
| 镜像构建 | ✅ / ❌ | |
| 单项目分析 | ✅ / ❌ | |
| 交互式模式 | ✅ / ❌ | |
| 批量分析 | ✅ / ❌ | |
| 自定义数据 | ✅ / ❌ | |
| Docker Compose | ✅ / ❌ | |
| 启动脚本 | ✅ / ❌ | |

## 问题记录

1. 问题描述
   - 解决方案

## 总结

配置状态: 可用 / 需要修复
```

---

**提示**: 建议在首次部署时完整执行所有测试，确保配置正确。后续更新时可以只运行相关的测试项。
