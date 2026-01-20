# 快速入门指南

## 5分钟上手代币经济学分析器

### 步骤 1: 安装依赖

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 步骤 2: 运行示例分析

```bash
# 单项目分析
python tokenomics_analyzer.py

# 批量分析
python batch_analyzer.py example_projects.json
```

### 步骤 3: 查看结果

分析完成后，会生成以下文件：

**单项目分析**:
- `tokenomics_report.md` - 详细分析报告
- `tokenomics_analysis.png` - 可视化图表

**批量分析**:
- `comparison_report.md` - 对比分析报告
- `comparison_chart.png` - 对比可视化
- `batch_results.csv` - 结果数据表

---

## 分析您自己的项目

### 方法 1: 交互式输入

```bash
python tokenomics_analyzer.py --interactive
```

按照提示输入项目的各项指标。

### 方法 2: 编写代码

创建一个Python脚本：

```python
from tokenomics_analyzer import TokenomicsAnalyzer

# 准备项目数据
data = {
    'utility_strength': 8,
    'usage_frequency': 7,
    'substitutability_risk': 8,
    'staking_ratio': 40,
    'avg_holding_period': 7,
    'lockup_mechanism': 8,
    'token_velocity': 8,
    'value_capture_mechanism': 8,
    'revenue_tokenization_rate': 50,
    'fee_burn_rate': 30,
    'staking_yield': 6,
    'inflation_rate': 2,
    'supply_concentration': 35,
    'vesting_schedule': 8,
    'burn_mint_equilibrium': 1.2,
    'governance_participation': 15,
    'governance_economics_alignment': 7,
    'governance_decentralization': 8,
    'dau_growth_rate': 20,
    'tvl_growth_rate': 25,
    'developer_activity': 8,
    'ecosystem_size': 7,
    'liquidity_depth': 8,
    'price_volatility': 8,
    'market_cap_rank': 30,
}

# 执行分析
analyzer = TokenomicsAnalyzer()
result = analyzer.analyze(data)

# 打印结果
print(f"总分: {result['total_score']:.2f}")
print(f"评级: {result['rating']}")

# 生成报告
analyzer.generate_report("My Project", "my_report.md")
analyzer.generate_visualization("My Project", "my_chart.png")
```

### 方法 3: 批量分析多个项目

创建一个JSON文件 `my_projects.json`:

```json
{
    "projects": [
        {
            "name": "Project A",
            "data": {
                "utility_strength": 8,
                "usage_frequency": 7,
                ...
            }
        },
        {
            "name": "Project B",
            "data": {
                ...
            }
        }
    ]
}
```

然后运行：

```bash
python batch_analyzer.py my_projects.json
```

---

## 理解评分结果

### 总分范围

- **8.0-10.0**: 卓越 - 极有可能成功
- **7.5-8.0**: 优秀 - 具备非常高的成功潜力
- **6.0-7.5**: 良好 - 具备一定的成功潜力
- **5.0-6.0**: 一般 - 存在一些风险
- **< 5.0**: 较差 - 存在重大缺陷

### 关键维度

按重要性排序：

1. **网络效应 (31.3%)** - 用户和TVL增长是最重要的
2. **实用性需求 (14.4%)** - 代币必须有真实用途
3. **供应模型 (13.5%)** - 通胀/通缩机制要合理
4. **市场表现 (12.8%)** - 流动性和波动性
5. **治理质量 (11.6%)** - 激励对齐的治理
6. **价值捕获 (11.1%)** - 将收入传递给持有者
7. **速度控制 (5.4%)** - 降低代币流通速度

---

## 常见问题

### Q: 如何获取项目数据？

**A**: 推荐使用以下数据源：
- **链上数据**: Dune Analytics, Nansen, Glassnode
- **财务数据**: Token Terminal, Messari
- **治理数据**: Tally, Snapshot, DeepDAO
- **市场数据**: CoinGecko, CoinMarketCap

### Q: 某些指标如何评分？

**A**: 对于主观指标（如"实用性强度"），建议：
1. 参考可比项目
2. 阅读白皮书和技术文档
3. 咨询行业专家
4. 使用1-10分制，5分为中等水平

### Q: 如何解读"加权得分贡献"？

**A**: 这显示了每个维度对总分的实际贡献。例如：
- 网络效应得分8.0，权重31.3%，贡献 = 8.0 × 0.313 = 2.50
- 速度控制得分6.0，权重5.4%，贡献 = 6.0 × 0.054 = 0.32

贡献越大，对总分影响越大。

### Q: 该工具能预测代币价格吗？

**A**: 不能。该工具评估的是项目的**基本面质量**和**长期成功潜力**，而非短期价格走势。价格受市场情绪、宏观环境等多种因素影响。

---

## 下一步

1. 阅读完整的 [README.md](README.md) 了解详细功能
2. 查看 [example_projects.json](example_projects.json) 学习数据格式
3. 分析您感兴趣的项目
4. 根据分析结果做出明智的投资决策

---

**提示**: 该工具仅供参考，不构成投资建议。请结合其他研究方法进行综合判断。
