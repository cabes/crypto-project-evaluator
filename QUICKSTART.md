# 快速开始指南 🚀

> 5 分钟内开始使用 Crypto Project Evaluator

---

## 📋 前置要求

- **操作系统**: Linux (Ubuntu/Debian/CentOS/RHEL/Fedora/Arch) 或 macOS/Windows (Docker)
- **Python**: 3.8+ (Linux 本地安装)
- **Docker**: 20.10+ (Docker 安装方式)
- **网络**: 互联网连接（访问免费 API）

---

## 🎯 三种安装方式

### 方式 1: 自动安装（Linux 推荐）⭐

**适合**: Linux 用户，想要本地安装

```bash
# 1. 克隆项目
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 2. 运行自动安装脚本
chmod +x install.sh
./install.sh

# 3. 激活虚拟环境
source venv/bin/activate

# 4. 运行示例分析
python3 tokenomics_analyzer.py
```

**安装脚本会自动**：
- ✅ 检测操作系统
- ✅ 安装 Python 3.11 和 pip
- ✅ 创建虚拟环境
- ✅ 安装所有依赖
- ✅ 安装中文字体
- ✅ 运行集成测试

**预计时间**: 3-5 分钟

---

### 方式 2: Docker（跨平台最简单）⭐⭐⭐

**适合**: macOS/Windows 用户，或想要快速体验

```bash
# 1. 克隆项目
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 2. 构建 Docker 镜像
docker-compose build

# 3. 运行分析
docker-compose up tokenomics-analyzer

# 4. 查看结果
ls output/
```

**预计时间**: 5-8 分钟（首次构建）

**便捷脚本**:
- Linux/macOS: `./run.sh`
- Windows: `run.bat`

---

### 方式 3: 手动安装（开发者）

**适合**: 想要自定义配置或开发

```bash
# 1. 克隆项目
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 2. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# 或
venv\Scripts\activate  # Windows

# 3. 安装依赖
pip3 install -r requirements.txt

# 4. 修复中文字体（可选，Linux）
sudo ./fix_chinese_fonts.sh

# 5. 运行测试
python3 test_integration.py

# 6. 开始使用
python3 end_to_end_workflow.py
```

**预计时间**: 5-10 分钟

---

## 🎬 第一次运行

### 示例 1: 分析单个项目（交互式）

```bash
# 激活虚拟环境（如果使用本地安装）
source venv/bin/activate

# 运行端到端工作流
python3 end_to_end_workflow.py
```

**交互式提示**:
```
请选择数据收集方式:
1. 使用免费数据源 (CoinGecko Demo + DeFiLlama)
2. 使用完整数据源 (需要 API Keys)
3. 手动输入数据
请输入选项 (1/2/3): 1

请输入项目 ID (例如: uniswap): uniswap

正在收集数据...
正在分析...
正在生成报告...

✅ 分析完成！
报告已保存到: output/uniswap_analysis_2026-01-20.md
可视化图表: output/uniswap_radar_chart.png
```

**输出文件**:
- `output/uniswap_analysis_2026-01-20.md` - 详细报告
- `output/uniswap_radar_chart.png` - 雷达图
- `output/uniswap_bar_chart.png` - 柱状图

---

### 示例 2: 批量分析（配置文件）

```bash
# 使用预定义的验证项目列表
python3 end_to_end_workflow.py --config validation_projects.json

# 或使用自定义配置
python3 end_to_end_workflow.py --config my_projects.json
```

**配置文件格式** (`my_projects.json`):
```json
{
  "projects": [
    {
      "id": "uniswap",
      "name": "Uniswap",
      "symbol": "UNI"
    },
    {
      "id": "aave",
      "name": "Aave",
      "symbol": "AAVE"
    }
  ]
}
```

**输出**:
- 每个项目的独立报告
- 对比分析报告（`output/comparison_report.md`）
- 排名图表（`output/projects_ranking.png`）

---

### 示例 3: 使用示例数据（快速测试）

```bash
# 使用预定义的示例数据
python3 tokenomics_analyzer.py
```

这会分析 `example_projects.json` 中的示例项目，无需联网。

---

## 📊 理解输出

### 1. 总分（0-10）

| 分数范围 | 评级 | 含义 |
|---|---|---|
| 8.0 - 10.0 | 优秀 | 极高的成功概率，强烈推荐 |
| 6.0 - 7.9 | 良好 | 较高的成功概率，值得关注 |
| 4.0 - 5.9 | 一般 | 中等风险，需要深入研究 |
| 0.0 - 3.9 | 较差 | 高风险，不推荐投资 |

### 2. 维度得分

- **网络效应** (31.3%) - 最重要的价值驱动因素
- **实用性需求** (14.4%) - 强制性使用需求
- **供应模型** (13.5%) - 通胀/通缩平衡
- **市场表现** (12.8%) - 流动性和波动性
- **治理质量** (11.6%) - 激励一致性
- **价值捕获** (11.1%) - 协议收入分配
- **速度控制** (5.4%) - 降低流通速度

### 3. 可视化图表

- **雷达图** - 7 个维度的综合表现
- **柱状图** - 各维度得分对比
- **热力图** - 27 个指标的详细得分（批量分析）

---

## 🔧 常见问题

### Q1: 中文字体显示为方框？

**解决方案**:
```bash
# 运行字体修复脚本
sudo ./fix_chinese_fonts.sh

# 或手动安装
sudo apt install -y fonts-noto-cjk  # Ubuntu/Debian
sudo yum install -y google-noto-sans-cjk-fonts  # CentOS/RHEL
```

### Q2: API 调用失败？

**可能原因**:
- 网络连接问题
- API Key 配置错误（如果使用付费 API）
- API 调用限制（CoinGecko Demo 限制 10,000 calls/月）

**解决方案**:
```bash
# 检查网络
ping api.coingecko.com

# 使用缓存减少 API 调用
# 缓存文件位于 data_cache/ 目录

# 查看缓存
ls data_cache/
```

### Q3: 权限错误？

**解决方案**:
```bash
# 修改目录权限
chmod 755 output/ data_cache/
sudo chown -R $USER:$USER .

# 或使用 sudo 运行（不推荐）
sudo python3 end_to_end_workflow.py
```

### Q4: 找不到项目数据？

**可能原因**:
- 项目 ID 错误（使用 CoinGecko 的项目 ID，如 `uniswap` 而不是 `UNI`）
- 项目太新或太小，CoinGecko 上没有数据

**解决方案**:
```bash
# 在 CoinGecko 上搜索正确的项目 ID
# https://www.coingecko.com/

# 或使用手动输入模式
python3 end_to_end_workflow.py
# 选择选项 3: 手动输入数据
```

---

## 📚 下一步

### 深入学习

- 📖 **LINUX_GUIDE.md** - Linux 详细使用指南
- 🐳 **DOCKER.md** - Docker 使用指南
- 🔌 **INTEGRATION_GUIDE.md** - 集成和自定义
- 💰 **LOW_COST_VALIDATION_PLAN.md** - 零成本验证方案

### 实际使用

- 📊 **PRACTICAL_USAGE_GUIDE.md** - 实际使用案例
- 🔗 **API_INTEGRATION_GUIDE.md** - API 集成指南
- 🧪 **TESTING.md** - 测试验证指南

### 高级功能

- **定时任务** - 使用 Cron 或 systemd 自动运行
- **自定义权重** - 根据投资策略调整维度权重
- **API 集成** - 将评估框架集成到自己的工具中

---

## 🎯 典型工作流

### 投资决策流程

```
1. 发现项目
   ↓
2. 快速筛选（使用免费数据，30 分钟/项目）
   ↓
3. 淘汰低分项目（总分 < 5.0）
   ↓
4. 深度研究（高分项目，2-3 小时/项目）
   ↓
5. 投资决策
```

### 模型验证流程

```
1. 选择历史项目（5 成功 + 5 失败）
   ↓
2. 收集数据（使用零成本方案）
   ↓
3. 运行批量分析
   ↓
4. 对比评分与实际结果
   ↓
5. 验证模型有效性
```

---

## 💡 最佳实践

### 数据收集

1. **优先使用缓存** - 减少 API 调用，避免超出限制
2. **定期更新** - 每周或每月更新数据
3. **交叉验证** - 使用多个数据源验证关键指标

### 分析评估

1. **关注总分** - 总分 > 7.5 的项目有极高的成功概率
2. **识别薄弱环节** - 重点关注得分低的维度
3. **对比同类项目** - 使用批量分析对比竞争对手

### 报告使用

1. **保存历史报告** - 跟踪项目随时间的变化
2. **分享给团队** - Markdown 格式易于分享和协作
3. **结合其他研究** - 本工具是决策的重要参考，但不是唯一依据

---

## 🚀 开始你的第一次分析

```bash
# 克隆项目
git clone https://github.com/cabes/crypto-project-evaluator.git
cd crypto-project-evaluator

# 自动安装（Linux）
./install.sh && source venv/bin/activate

# 或使用 Docker（跨平台）
docker-compose up tokenomics-analyzer

# 运行分析
python3 end_to_end_workflow.py

# 查看结果
cat output/*.md
```

**祝你投资成功！** 🎉

---

## 📞 需要帮助？

- 📖 查看完整文档: [README.md](README.md)
- 🐛 报告问题: [GitHub Issues](https://github.com/cabes/crypto-project-evaluator/issues)
- 💬 讨论交流: [GitHub Discussions](https://github.com/cabes/crypto-project-evaluator/discussions)

---

**Built with ❤️ by the Crypto Research Community**

*Last updated: 2026-01-20*
