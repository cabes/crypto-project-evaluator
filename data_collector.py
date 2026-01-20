#!/usr/bin/env python3
"""
Automated Data Collector for Crypto Project Evaluator
Integrates with multiple APIs to automatically collect the 27 indicators
"""

import requests
import time
import os
from datetime import datetime, timedelta
from typing import Dict, Optional
import json

class DataCollector:
    """Collects data from various crypto data APIs"""
    
    def __init__(self):
        """Initialize API clients with keys from environment variables"""
        self.coingecko_key = os.getenv("COINGECKO_API_KEY")
        self.dune_key = os.getenv("DUNE_API_KEY")
        self.token_terminal_key = os.getenv("TOKEN_TERMINAL_API_KEY")
        
        self.coingecko_base = "https://api.coingecko.com/api/v3"
        self.defillama_base = "https://api.llama.fi"
        self.dune_base = "https://api.dune.com/api/v1"
        self.token_terminal_base = "https://api.tokenterminal.com/v2"
        
    def collect_all_data(self, project_config: Dict) -> Dict:
        """
        Collect all 27 indicators for a project
        
        Args:
            project_config: Dictionary containing project identifiers
                {
                    "name": "Uniswap",
                    "coingecko_id": "uniswap",
                    "defillama_slug": "uniswap",
                    "token_terminal_id": "uniswap",
                    "contract_address": "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"
                }
        
        Returns:
            Dictionary with all 27 indicators scored 1-10
        """
        print(f"\n🔍 Collecting data for {project_config['name']}...")
        
        data = {}
        
        # Network Effects (4 indicators)
        print("  📊 Collecting network effects data...")
        data.update(self._collect_network_effects(project_config))
        
        # Utility Demand (3 indicators)
        print("  🔧 Collecting utility demand data...")
        data.update(self._collect_utility_demand(project_config))
        
        # Velocity Control (4 indicators)
        print("  ⚡ Collecting velocity control data...")
        data.update(self._collect_velocity_control(project_config))
        
        # Value Capture (4 indicators)
        print("  💰 Collecting value capture data...")
        data.update(self._collect_value_capture(project_config))
        
        # Supply Model (4 indicators)
        print("  📈 Collecting supply model data...")
        data.update(self._collect_supply_model(project_config))
        
        # Governance (3 indicators)
        print("  🏛️  Collecting governance data...")
        data.update(self._collect_governance(project_config))
        
        # Market Performance (3 indicators)
        print("  📉 Collecting market performance data...")
        data.update(self._collect_market_performance(project_config))
        
        print(f"✅ Data collection complete for {project_config['name']}")
        return data
    
    def _collect_network_effects(self, config: Dict) -> Dict:
        """Collect network effects indicators"""
        data = {}
        
        # DAU Growth Rate - from Dune Analytics or estimate from CoinGecko volume
        if self.dune_key and config.get("dune_query_id"):
            # TODO: Implement Dune query execution
            data["dau_growth"] = 5  # Placeholder
        else:
            # Fallback: estimate from volume growth
            volume_data = self._get_coingecko_volume_growth(config["coingecko_id"])
            data["dau_growth"] = min(10, max(1, volume_data / 10))  # Scale to 1-10
        
        # TVL Growth Rate - from DeFiLlama
        if config.get("defillama_slug"):
            tvl_growth = self._get_defillama_tvl_growth(config["defillama_slug"])
            data["tvl_growth"] = min(10, max(1, tvl_growth / 5))  # Scale: 50%+ = 10
        else:
            data["tvl_growth"] = 5  # Default
        
        # Developer Activity - Manual input required
        data["developer_activity"] = 5  # Placeholder - requires GitHub API
        
        # Ecosystem Size - Manual input required
        data["ecosystem_size"] = 5  # Placeholder - requires manual research
        
        return data
    
    def _collect_utility_demand(self, config: Dict) -> Dict:
        """Collect utility demand indicators (mostly subjective)"""
        # These require manual assessment based on whitepaper/docs
        return {
            "utility_strength": 5,  # Manual: Is token mandatory?
            "usage_frequency": 5,   # Manual: How often is token used?
            "substitution_risk": 5  # Manual: Can it be replaced?
        }
    
    def _collect_velocity_control(self, config: Dict) -> Dict:
        """Collect velocity control indicators"""
        data = {}
        
        # Staking Rate - from Staking Rewards or chain data
        data["staking_rate"] = 5  # Placeholder - requires staking API
        
        # Average Holding Period - from Nansen or estimate
        data["holding_period"] = 5  # Placeholder - requires Nansen
        
        # Lock-up Mechanisms - Manual assessment
        data["lockup_mechanism"] = 5  # Manual: veToken, esToken, etc.
        
        # Token Velocity - Calculate from CoinGecko data
        velocity = self._calculate_token_velocity(config["coingecko_id"])
        data["token_velocity"] = velocity
        
        return data
    
    def _collect_value_capture(self, config: Dict) -> Dict:
        """Collect value capture indicators"""
        data = {}
        
        # Value Capture Mechanism - Manual assessment
        data["value_capture_mechanism"] = 5  # Manual: Fee sharing, burning, etc.
        
        # Revenue Tokenization Rate - from Token Terminal
        if self.token_terminal_key and config.get("token_terminal_id"):
            # TODO: Implement Token Terminal API call
            data["revenue_tokenization"] = 5  # Placeholder
        else:
            data["revenue_tokenization"] = 5  # Default
        
        # Fee Burn Rate - from chain data or Dune
        data["fee_burn_rate"] = 5  # Placeholder - requires Dune query
        
        # Staking Yield - from Staking Rewards
        data["staking_yield"] = 5  # Placeholder - requires staking API
        
        return data
    
    def _collect_supply_model(self, config: Dict) -> Dict:
        """Collect supply model indicators"""
        data = {}
        
        # Inflation Rate - from CoinGecko or chain data
        coin_data = self._get_coingecko_coin_data(config["coingecko_id"])
        if coin_data:
            # Calculate inflation from supply data
            data["inflation_rate"] = 5  # Placeholder - requires historical supply
        else:
            data["inflation_rate"] = 5
        
        # Supply Concentration - from Etherscan/chain explorer
        data["supply_concentration"] = 5  # Placeholder - requires chain data
        
        # Unlock Schedule - Manual from Token Unlocks
        data["unlock_schedule"] = 5  # Manual: Check token.unlocks.app
        
        # Burn/Mint Balance - from chain data
        data["burn_mint_balance"] = 5  # Placeholder - requires Dune query
        
        return data
    
    def _collect_governance(self, config: Dict) -> Dict:
        """Collect governance indicators"""
        return {
            "governance_participation": 5,  # Requires Snapshot/Tally API
            "incentive_alignment": 5,       # Manual: Risk-reward binding
            "governance_decentralization": 5  # Manual: Whale dominance check
        }
    
    def _collect_market_performance(self, config: Dict) -> Dict:
        """Collect market performance indicators"""
        data = {}
        
        coin_data = self._get_coingecko_coin_data(config["coingecko_id"])
        
        if coin_data:
            # Liquidity Depth - from CoinGecko
            volume = coin_data.get("total_volume", {}).get("usd", 0)
            market_cap = coin_data.get("market_cap", {}).get("usd", 1)
            liquidity_ratio = volume / market_cap if market_cap > 0 else 0
            data["liquidity_depth"] = min(10, max(1, liquidity_ratio * 50))
            
            # Price Volatility - from CoinGecko
            volatility = abs(coin_data.get("market_data", {}).get("price_change_percentage_30d", 0))
            data["price_volatility"] = max(1, 10 - (volatility / 10))  # Lower volatility = higher score
            
            # Market Cap Rank
            rank = coin_data.get("market_cap_rank", 500)
            data["market_cap_rank"] = max(1, 10 - (rank / 50))  # Top 50 = high score
        else:
            data["liquidity_depth"] = 5
            data["price_volatility"] = 5
            data["market_cap_rank"] = 5
        
        return data
    
    # Helper methods for API calls
    
    def _get_coingecko_coin_data(self, coin_id: str) -> Optional[Dict]:
        """Get coin data from CoinGecko"""
        try:
            url = f"{self.coingecko_base}/coins/{coin_id}"
            params = {
                "localization": "false",
                "tickers": "false",
                "market_data": "true",
                "community_data": "false",
                "developer_data": "false"
            }
            headers = {}
            if self.coingecko_key:
                headers["x-cg-demo-api-key"] = self.coingecko_key
            
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"    ⚠️  CoinGecko API error: {e}")
            return None
    
    def _get_coingecko_volume_growth(self, coin_id: str) -> float:
        """Calculate volume growth rate"""
        try:
            url = f"{self.coingecko_base}/coins/{coin_id}/market_chart"
            params = {"vs_currency": "usd", "days": "30"}
            headers = {}
            if self.coingecko_key:
                headers["x-cg-demo-api-key"] = self.coingecko_key
            
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            volumes = data.get("total_volumes", [])
            if len(volumes) >= 30:
                recent_avg = sum([v[1] for v in volumes[-7:]]) / 7
                old_avg = sum([v[1] for v in volumes[:7]]) / 7
                growth = ((recent_avg - old_avg) / old_avg) * 100 if old_avg > 0 else 0
                return growth
            return 0
        except Exception as e:
            print(f"    ⚠️  Volume growth calculation error: {e}")
            return 0
    
    def _get_defillama_tvl_growth(self, protocol_slug: str) -> float:
        """Get TVL growth rate from DeFiLlama"""
        try:
            url = f"{self.defillama_base}/protocol/{protocol_slug}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            tvl_data = data.get("tvl", [])
            if len(tvl_data) >= 30:
                latest_tvl = tvl_data[-1]["totalLiquidityUSD"]
                tvl_30d_ago = tvl_data[-30]["totalLiquidityUSD"]
                growth = ((latest_tvl - tvl_30d_ago) / tvl_30d_ago) * 100 if tvl_30d_ago > 0 else 0
                return growth
            return 0
        except Exception as e:
            print(f"    ⚠️  DeFiLlama API error: {e}")
            return 0
    
    def _calculate_token_velocity(self, coin_id: str) -> int:
        """Calculate token velocity (lower is better)"""
        coin_data = self._get_coingecko_coin_data(coin_id)
        if not coin_data:
            return 5
        
        try:
            volume = coin_data.get("market_data", {}).get("total_volume", {}).get("usd", 0)
            market_cap = coin_data.get("market_data", {}).get("market_cap", {}).get("usd", 1)
            velocity = volume / market_cap if market_cap > 0 else 0
            
            # Lower velocity = higher score
            if velocity < 0.01:
                return 10
            elif velocity < 0.05:
                return 8
            elif velocity < 0.1:
                return 6
            elif velocity < 0.2:
                return 4
            else:
                return 2
        except Exception:
            return 5


def main():
    """Example usage"""
    collector = DataCollector()
    
    # Example project configuration
    project = {
        "name": "Uniswap",
        "coingecko_id": "uniswap",
        "defillama_slug": "uniswap",
        "token_terminal_id": "uniswap",
        "contract_address": "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"
    }
    
    # Collect data
    data = collector.collect_all_data(project)
    
    # Print results
    print("\n📊 Collected Data:")
    print(json.dumps(data, indent=2))
    
    # Save to file
    output_file = f"{project['name'].lower()}_data.json"
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"\n💾 Data saved to {output_file}")


if __name__ == "__main__":
    main()
