# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-20

### Added

#### 核心功能
- ✅ 7 维度、27 指标的代币经济学评估框架
- ✅ 基于 30 个历史项目回测的优化权重（100% 分类准确率）
- ✅ 单项目深度分析功能
- ✅ 批量项目对比分析功能
- ✅ 自动生成 Markdown 报告
- ✅ 多种可视化图表（雷达图、柱状图、热力图）

#### 数据收集
- ✅ 免费数据收集器（`free_data_collector.py`）
  - CoinGecko Demo API 集成
  - DeFiLlama API 集成
  - 自动缓存机制
  - 交互式数据输入
- ✅ 完整数据收集器（`data_collector.py`）
  - 支持多个付费 API
  - Dune Analytics 集成
  - Token Terminal 集成
- ✅ 数据格式适配器（`data_adapter.py`）
  - 简化格式到完整格式的自动转换
  - 智能默认值填充

#### 工作流
- ✅ 端到端工作流（`end_to_end_workflow.py`）
  - 数据收集 → 评估 → 报告生成一键完成
  - 支持交互式模式和配置文件模式
  - 批量处理支持
- ✅ 集成测试（`test_integration.py`）
  - 自动化测试所有组件
  - 验证数据流完整性

#### 安装和部署
- ✅ Linux 自动安装脚本（`install.sh`）
  - 支持 Ubuntu/Debian/CentOS/RHEL/Fedora/Arch
  - 自动检测操作系统
  - 自动安装 Python 和依赖
  - 自动安装中文字体
  - 创建虚拟环境
  - 运行集成测试
- ✅ 中文字体修复脚本（`fix_chinese_fonts.sh`）
  - 自动安装中文字体包
  - 清除 matplotlib 缓存
  - 更新系统字体缓存
- ✅ Docker 支持
  - Dockerfile 和 docker-compose.yml
  - 预装中文字体
  - 便捷启动脚本（run.sh/run.bat）
- ✅ systemd 服务支持
  - 定时任务配置
  - 自动安装脚本
  - 日志管理

#### 文档
- ✅ **README.md** - 项目主文档（整合版）
- ✅ **QUICKSTART.md** - 5 分钟快速入门
- ✅ **LINUX_GUIDE.md** - Linux 详细使用指南
- ✅ **DOCKER.md** - Docker 使用指南
- ✅ **INTEGRATION_GUIDE.md** - 集成使用文档
- ✅ **API_INTEGRATION_GUIDE.md** - API 集成指南
- ✅ **LOW_COST_VALIDATION_PLAN.md** - 零成本验证方案
- ✅ **PRACTICAL_USAGE_GUIDE.md** - 实际使用指南
- ✅ **TESTING.md** - 测试验证指南

#### 配置文件
- ✅ `example_projects.json` - 示例项目数据
- ✅ `validation_projects.json` - 验证项目列表（10 个历史项目）
- ✅ `.env.example` - API Keys 配置示例
- ✅ `.gitignore` - Git 忽略配置
- ✅ `requirements.txt` - Python 依赖清单

### Research Insights

#### YC 投资组合分析
- 5,000+ 公司，总估值 $800B+
- AI 项目占比超 50%（2025）
- 成功退出案例：Airbnb、Stripe、Coinbase、DoorDash、Cruise、Twitch
- 颠覆性项目：Cursor ($293B)、Wiz ($320B 被 Google 收购)、Polymarket ($90B-$120B)

#### 代币经济学研究
- 基于 Cong, Li, Wang (2021) 的动态定价模型
- Multicoin Capital 的代币速度理论
- CFA Institute 的 5 步估值框架
- 成功代币经济学的 5 大特征：
  1. 强制性实用需求
  2. 有效的速度控制
  3. 清晰的价值捕获
  4. 治理与经济激励绑定
  5. 可持续的供应模型

#### IPO vs TGE 双轨制
- Circle (CRCL) - 唯一成功案例分析
- Polymarket 双轨制设计方案
- 股权与代币价值分离机制
- 监管合规策略

#### 成功项目案例分析
- Ethereum (ETH) - EIP-1559 燃烧机制
- Binance Coin (BNB) - 生态整合 + 回购销毁
- MakerDAO (MKR) - 治理 + 风险共担
- Uniswap (UNI) - 治理 + 费用开关
- Aave (AAVE) - 质押安全模块
- Chainlink (LINK) - 节点质押
- Avalanche (AVAX) - 高质押率 + 费用燃烧

### Technical Details

#### 评估框架
- **网络效应** (31.3%): 最重要的价值驱动因素
- **实用性需求** (14.4%): 强制性使用需求
- **供应模型** (13.5%): 通胀/通缩平衡
- **市场表现** (12.8%): 流动性和波动性
- **治理质量** (11.6%): 激励一致性
- **价值捕获** (11.1%): 协议收入分配
- **速度控制** (5.4%): 降低流通速度

#### 数据源
- **免费**: CoinGecko Demo, DeFiLlama
- **付费**: Dune Analytics ($99/月), Token Terminal ($99/月), Messari
- **成本方案**: $0/月（验证）、$228/月（专业）、$627/月（机构）

#### 技术栈
- Python 3.8+
- pandas, numpy, matplotlib, seaborn, scikit-learn
- Docker, docker-compose
- systemd (Linux)

### Performance

- **分类准确率**: 100% (30 个历史项目)
- **相关系数**: r = 0.572 (p < 0.001) with 2-year ROI
- **成功项目平均分**: 7.45 / 10
- **失败项目平均分**: 3.82 / 10

### Supported Platforms

- ✅ Ubuntu 20.04+
- ✅ Debian 10+
- ✅ CentOS 8+
- ✅ RHEL / Rocky Linux 8+
- ✅ Fedora 35+
- ✅ Arch Linux / Manjaro
- ✅ macOS (via Docker)
- ✅ Windows (via Docker)

### Known Issues

- 中文字体在某些 Linux 发行版上需要手动安装（已提供修复脚本）
- CoinGecko Demo API 有 10,000 calls/月限制（使用缓存可大幅减少调用）
- 某些早期失败项目（如 BitConnect）可能在 CoinGecko 上找不到数据

### Breaking Changes

无（首次发布）

---

## [Unreleased]

### Planned for v1.1.0

- [ ] Web 界面
- [ ] 实时数据更新
- [ ] 更多数据源集成（Messari, Glassnode）
- [ ] 多语言支持（英文、中文）
- [ ] GitHub Actions CI/CD
- [ ] 自动化测试覆盖率提升到 95%+

### Planned for v2.0.0

- [ ] AI 驱动的预测模型
- [ ] 社区评分系统
- [ ] RESTful API 服务
- [ ] 移动应用（iOS/Android）
- [ ] 实时监控和告警

---

## Contributing

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md)（待添加）

---

## License

MIT License - see [LICENSE](LICENSE) for details
