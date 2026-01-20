# 数据 API 集成指南

本指南详细说明运行 Crypto Project Evaluator 所需的数据 API，以及如何获取和使用它们。

---

## 📊 数据需求概览

评估工具需要 27 个指标的数据，这些数据可以通过以下 API 获取：

| 数据类型 | 所需 API | 免费/付费 | 优先级 |
|---|---|---|---|
| 价格和市值数据 | CoinGecko API | 免费/付费 | ⭐⭐⭐ 必需 |
| 链上数据（TVL, DAU）| Dune Analytics / DeFiLlama | 免费/付费 | ⭐⭐⭐ 必需 |
| 协议财务数据 | Token Terminal | 付费 | ⭐⭐ 推荐 |
| 质押数据 | Staking Rewards | 免费 | ⭐⭐ 推荐 |
| 治理数据 | Snapshot / Tally | 免费 | ⭐ 可选 |
| 代币解锁数据 | Token Unlocks | 免费 | ⭐ 可选 |

---

## 1. CoinGecko API（必需）

### 用途
获取价格、市值、交易量、流动性等基础市场数据。

### 覆盖的指标
- 市值排名
- 价格波动性
- 流动性深度
- 交易量数据

### 获取 API Key

**步骤**：
1. 访问 https://www.coingecko.com/en/api
2. 点击 "Get API Key"
3. 注册账户并选择计划：
   - **Demo Plan**: 免费，10,000 calls/月，适合测试
   - **Analyst Plan**: $129/月，500,000 calls/月，推荐用于生产

### API 文档
https://docs.coingecko.com/

### Python 示例

```python
import requests

API_KEY = "your_coingecko_api_key"
BASE_URL = "https://api.coingecko.com/api/v3"

def get_coin_data(coin_id):
    """获取代币的市场数据"""
    url = f"{BASE_URL}/coins/{coin_id}"
    params = {
        "localization": "false",
        "tickers": "false",
        "market_data": "true",
        "community_data": "false",
        "developer_data": "false"
    }
    headers = {"x-cg-demo-api-key": API_KEY}
    
    response = requests.get(url, params=params, headers=headers)
    data = response.json()
    
    return {
        "market_cap_rank": data["market_cap_rank"],
        "price_change_24h": data["market_data"]["price_change_percentage_24h"],
        "market_cap": data["market_data"]["market_cap"]["usd"],
        "total_volume": data["market_data"]["total_volume"]["usd"],
        "circulating_supply": data["market_data"]["circulating_supply"]
    }

# 使用示例
uniswap_data = get_coin_data("uniswap")
print(uniswap_data)
```

### 关键 Endpoints

| Endpoint | 用途 | 示例 |
|---|---|---|
| `/coins/{id}` | 获取代币详细信息 | `/coins/uniswap` |
| `/coins/{id}/market_chart` | 获取历史价格数据 | `/coins/uniswap/market_chart?days=30` |
| `/coins/markets` | 获取多个代币的市场数据 | `/coins/markets?vs_currency=usd&ids=bitcoin,ethereum` |

---

## 2. DeFiLlama API（免费，推荐）

### 用途
获取 DeFi 协议的 TVL（Total Value Locked）数据。

### 覆盖的指标
- TVL 增长率
- 协议收入（部分项目）

### 无需 API Key
DeFiLlama API 完全免费，无需注册。

### API 文档
https://defillama.com/docs/api

### Python 示例

```python
import requests

BASE_URL = "https://api.llama.fi"

def get_protocol_tvl(protocol_slug):
    """获取协议的 TVL 数据"""
    url = f"{BASE_URL}/protocol/{protocol_slug}"
    response = requests.get(url)
    data = response.json()
    
    # 获取最近的 TVL 数据
    tvl_data = data["tvl"]
    latest_tvl = tvl_data[-1]["totalLiquidityUSD"]
    
    # 计算 30 天增长率
    if len(tvl_data) >= 30:
        tvl_30d_ago = tvl_data[-30]["totalLiquidityUSD"]
        growth_rate = ((latest_tvl - tvl_30d_ago) / tvl_30d_ago) * 100
    else:
        growth_rate = 0
    
    return {
        "latest_tvl": latest_tvl,
        "tvl_growth_30d": growth_rate
    }

# 使用示例
aave_tvl = get_protocol_tvl("aave")
print(aave_tvl)
```

---

## 3. Dune Analytics API（付费，强烈推荐）

### 用途
获取链上数据，如 DAU（Daily Active Users）、交易数、用户增长等。

### 覆盖的指标
- DAU 增长率
- 用户活跃度
- 交易频率
- 开发者活动（需要自定义查询）

### 获取 API Key

**步骤**：
1. 访问 https://dune.com/
2. 注册账户并订阅付费计划（Plus 或 Premium）
3. 在 Settings → API Keys 中生成 API Key

**定价**：
- Free Plan: 无 API 访问
- Plus Plan: $99/月，包含 API 访问
- Premium Plan: $399/月，更高配额

### API 文档
https://docs.dune.com/api-reference/overview/introduction

### Python 示例

```python
import requests
import time

API_KEY = "your_dune_api_key"
BASE_URL = "https://api.dune.com/api/v1"

def execute_query(query_id, params=None):
    """执行 Dune 查询"""
    url = f"{BASE_URL}/query/{query_id}/execute"
    headers = {"X-Dune-API-Key": API_KEY}
    
    response = requests.post(url, json={"query_parameters": params or {}}, headers=headers)
    execution_id = response.json()["execution_id"]
    
    # 等待查询完成
    while True:
        status_url = f"{BASE_URL}/execution/{execution_id}/status"
        status_response = requests.get(status_url, headers=headers)
        state = status_response.json()["state"]
        
        if state == "QUERY_STATE_COMPLETED":
            break
        elif state == "QUERY_STATE_FAILED":
            raise Exception("Query failed")
        
        time.sleep(2)
    
    # 获取结果
    results_url = f"{BASE_URL}/execution/{execution_id}/results"
    results = requests.get(results_url, headers=headers)
    return results.json()["result"]["rows"]

# 使用示例（需要先在 Dune 上创建查询）
# query_id = 123456  # 您的查询 ID
# dau_data = execute_query(query_id, params={"protocol": "uniswap"})
```

### 常用查询模板

您需要在 Dune 上创建以下查询：

**1. DAU 增长率查询**
```sql
SELECT 
    DATE_TRUNC('day', block_time) as date,
    COUNT(DISTINCT "from") as daily_active_users
FROM ethereum.transactions
WHERE "to" = '0x...'  -- 协议合约地址
    AND block_time >= NOW() - INTERVAL '90 days'
GROUP BY 1
ORDER BY 1 DESC
```

**2. TVL 查询**（如果 DeFiLlama 没有数据）
```sql
-- 根据具体协议定制
```

---

## 4. Token Terminal API（付费，可选）

### 用途
获取标准化的协议财务数据。

### 覆盖的指标
- 协议收入
- 费用数据
- P/F Ratio（市值/费用比）
- 用户数据

### 获取 API Key

**步骤**：
1. 访问 https://tokenterminal.com/
2. 订阅 Pro Plan（$99/月）
3. 在账户设置中生成 API Key

### API 文档
https://tokenterminal.com/docs/api-reference/introduction

### Python 示例

```python
import requests

API_KEY = "your_token_terminal_api_key"
BASE_URL = "https://api.tokenterminal.com/v2"

def get_protocol_metrics(project_id):
    """获取协议的财务指标"""
    url = f"{BASE_URL}/projects/{project_id}/metrics"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    
    response = requests.get(url, headers=headers)
    data = response.json()
    
    return {
        "revenue_30d": data["revenue_30d"],
        "fees_30d": data["fees_30d"],
        "active_users": data["active_users"],
        "tvl": data["tvl"]
    }

# 使用示例
uniswap_metrics = get_protocol_metrics("uniswap")
print(uniswap_metrics)
```

---

## 5. 其他免费数据源

### Staking Rewards API（免费）

**用途**: 获取质押数据

**API 文档**: https://www.stakingrewards.com/api

**示例**:
```python
def get_staking_data(asset_slug):
    url = f"https://api.stakingrewards.com/public/query"
    query = f"""
    {{
      asset(slug: "{asset_slug}") {{
        name
        metrics {{
          stakingRatio
          realRewardRate
        }}
      }}
    }}
    """
    response = requests.post(url, json={"query": query})
    return response.json()
```

### Snapshot API（免费）

**用途**: 获取治理数据

**API 文档**: https://docs.snapshot.org/tools/api

**GraphQL Endpoint**: https://hub.snapshot.org/graphql

### Token Unlocks（免费）

**用途**: 获取代币解锁时间表

**网站**: https://token.unlocks.app/

（注：Token Unlocks 没有公开 API，需要手动查询或爬取）

---

## 6. 推荐的 API 组合方案

### 方案 A: 最小化成本（适合个人用户）

| API | 成本 | 覆盖指标 |
|---|---|---|
| CoinGecko Demo | 免费 | 市场数据（6个指标） |
| DeFiLlama | 免费 | TVL 数据（2个指标） |
| 手动收集 | 时间成本 | 其他 19 个指标 |
| **总成本** | **$0/月** | **覆盖率: 30%** |

### 方案 B: 平衡方案（推荐）

| API | 成本 | 覆盖指标 |
|---|---|---|
| CoinGecko Analyst | $129/月 | 市场数据（6个指标） |
| DeFiLlama | 免费 | TVL 数据（2个指标） |
| Dune Analytics Plus | $99/月 | 链上数据（8个指标） |
| 手动收集 | 时间成本 | 其他 11 个指标 |
| **总成本** | **$228/月** | **覆盖率: 60%** |

### 方案 C: 全自动化（适合机构）

| API | 成本 | 覆盖指标 |
|---|---|---|
| CoinGecko Analyst | $129/月 | 市场数据（6个指标） |
| DeFiLlama | 免费 | TVL 数据（2个指标） |
| Dune Analytics Premium | $399/月 | 链上数据（10个指标） |
| Token Terminal Pro | $99/月 | 协议财务（5个指标） |
| 手动收集 | 时间成本 | 其他 4 个指标 |
| **总成本** | **$627/月** | **覆盖率: 85%** |

---

## 7. 实施步骤

### 步骤 1: 选择方案

根据您的预算和需求选择上述方案之一。

### 步骤 2: 注册并获取 API Keys

按照各 API 的说明注册并获取 API Key。

### 步骤 3: 配置环境变量

创建 `.env` 文件：

```bash
# .env
COINGECKO_API_KEY=your_coingecko_key
DUNE_API_KEY=your_dune_key
TOKEN_TERMINAL_API_KEY=your_token_terminal_key
```

### 步骤 4: 使用增强版数据收集脚本

我将为您创建一个自动化数据收集脚本（见下一节）。

---

## 8. 注意事项

### Rate Limits（速率限制）

所有 API 都有速率限制，请注意：

| API | 免费版限制 | 付费版限制 |
|---|---|---|
| CoinGecko | 10-30 calls/分钟 | 500 calls/分钟 |
| DeFiLlama | 无限制 | N/A |
| Dune Analytics | 无 API 访问 | 根据计划不同 |
| Token Terminal | 无免费版 | 根据计划不同 |

### 成本优化建议

1. **缓存数据**: 将 API 响应缓存到本地，避免重复请求。
2. **批量请求**: 尽可能使用批量 endpoints（如 CoinGecko 的 `/coins/markets`）。
3. **定期更新**: 大部分数据不需要实时更新，每天或每周更新一次即可。
4. **优先级**: 先实现高优先级的 API 集成，手动收集低优先级数据。

---

## 9. 下一步

我将为您创建：

1. **自动化数据收集脚本** (`data_collector.py`) - 集成上述所有 API
2. **配置文件模板** (`.env.example`) - API Key 配置示例
3. **使用文档** - 如何运行自动化脚本

这将大大减少手动数据收集的工作量！
