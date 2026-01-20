#!/usr/bin/env python3
"""
Free Data Collector - Zero-cost data collection for model validation
Uses only free APIs and public data sources
"""

import requests
import time
import json
import os
from typing import Dict, Optional
from datetime import datetime

class FreeDataCollector:
    """Collects data using only free APIs and public sources"""
    
    def __init__(self, coingecko_api_key: Optional[str] = None):
        """
        Initialize with optional CoinGecko Demo API key
        
        Args:
            coingecko_api_key: Optional CoinGecko API key (Demo plan is free)
        """
        self.coingecko_key = coingecko_api_key or os.getenv("COINGECKO_API_KEY")
        self.coingecko_base = "https://api.coingecko.com/api/v3"
        self.defillama_base = "https://api.llama.fi"
        
        # Cache directory
        self.cache_dir = "data_cache"
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def collect_simplified_data(self, project_config: Dict) -> Dict:
        """
        Collect simplified 15-indicator dataset using only free sources
        
        Args:
            project_config: {
                "name": "Uniswap",
                "coingecko_id": "uniswap",
                "defillama_slug": "uniswap" (optional)
            }
        
        Returns:
            Dictionary with 15 core indicators (1-10 scale)
        """
        print(f"\n🔍 Collecting FREE data for {project_config['name']}...")
        
        data = {}
        
        # Get CoinGecko data (covers multiple indicators)
        coin_data = self._get_cached_coingecko_data(project_config["coingecko_id"])
        
        if coin_data:
            # Network Effects (3 indicators)
            print("  📊 Network effects...")
            data["tvl_growth"] = self._estimate_tvl_growth(project_config, coin_data)
            data["volume_growth"] = self._calculate_volume_growth(coin_data)
            data["market_cap_rank"] = self._score_market_cap_rank(coin_data)
            
            # Utility Demand (2 indicators) - Manual input required
            print("  🔧 Utility demand (manual input needed)...")
            data["utility_strength"] = self._prompt_manual_score(
                "Utility Strength",
                "Is the token MANDATORY for using the protocol? (10=must use, 1=optional)"
            )
            data["usage_frequency"] = self._prompt_manual_score(
                "Usage Frequency",
                "How often do users need the token? (10=daily, 1=rarely)"
            )
            
            # Velocity Control (2 indicators)
            print("  ⚡ Velocity control...")
            data["staking_rate"] = self._estimate_staking_rate(project_config)
            data["token_velocity"] = self._calculate_token_velocity(coin_data)
            
            # Value Capture (2 indicators) - Manual input
            print("  💰 Value capture (manual input needed)...")
            data["value_capture_mechanism"] = self._prompt_manual_score(
                "Value Capture Mechanism",
                "How effective is value capture? (10=fee burn/revenue share, 1=none)"
            )
            data["fee_burn_rate"] = self._estimate_fee_burn_rate(project_config)
            
            # Supply Model (2 indicators)
            print("  📈 Supply model...")
            data["inflation_rate"] = self._estimate_inflation_rate(coin_data)
            data["supply_concentration"] = self._estimate_supply_concentration()
            
            # Governance (2 indicators) - Manual input
            print("  🏛️  Governance (manual input needed)...")
            data["governance_participation"] = self._prompt_manual_score(
                "Governance Participation",
                "Governance participation rate? (10=>20%, 1=<1%)"
            )
            data["incentive_alignment"] = self._prompt_manual_score(
                "Incentive Alignment",
                "Are governance and economic incentives aligned? (10=perfect, 1=misaligned)"
            )
            
            # Market Performance (2 indicators)
            print("  📉 Market performance...")
            data["liquidity_depth"] = self._calculate_liquidity_depth(coin_data)
            data["price_volatility"] = self._calculate_price_volatility(coin_data)
        else:
            print("  ⚠️  Failed to get CoinGecko data. Using defaults.")
            # Fill with default values
            for key in ["tvl_growth", "volume_growth", "market_cap_rank", "utility_strength",
                       "usage_frequency", "staking_rate", "token_velocity", 
                       "value_capture_mechanism", "fee_burn_rate", "inflation_rate",
                       "supply_concentration", "governance_participation", 
                       "incentive_alignment", "liquidity_depth", "price_volatility"]:
                data[key] = 5
        
        print(f"✅ Data collection complete for {project_config['name']}")
        return data
    
    def _get_cached_coingecko_data(self, coin_id: str) -> Optional[Dict]:
        """Get CoinGecko data with caching to save API calls"""
        cache_file = os.path.join(self.cache_dir, f"{coin_id}_{datetime.now().date()}.json")
        
        # Check cache
        if os.path.exists(cache_file):
            print(f"    📁 Using cached data for {coin_id}")
            with open(cache_file, 'r') as f:
                return json.load(f)
        
        # Fetch from API
        try:
            url = f"{self.coingecko_base}/coins/{coin_id}"
            params = {
                "localization": "false",
                "tickers": "false",
                "market_data": "true",
                "community_data": "false",
                "developer_data": "true",
                "sparkline": "false"
            }
            headers = {}
            if self.coingecko_key:
                headers["x-cg-demo-api-key"] = self.coingecko_key
            
            print(f"    🌐 Fetching data from CoinGecko...")
            response = requests.get(url, params=params, headers=headers, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            # Cache the result
            with open(cache_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            time.sleep(1)  # Rate limiting
            return data
        except Exception as e:
            print(f"    ⚠️  CoinGecko API error: {e}")
            return None
    
    def _estimate_tvl_growth(self, config: Dict, coin_data: Dict) -> int:
        """Estimate TVL growth from DeFiLlama or market cap growth"""
        if config.get("defillama_slug"):
            try:
                url = f"{self.defillama_base}/protocol/{config['defillama_slug']}"
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()
                
                tvl_data = data.get("tvl", [])
                if len(tvl_data) >= 30:
                    latest = tvl_data[-1]["totalLiquidityUSD"]
                    month_ago = tvl_data[-30]["totalLiquidityUSD"]
                    growth = ((latest - month_ago) / month_ago) * 100 if month_ago > 0 else 0
                    
                    # Score: 50%+ = 10, 0% = 5, negative = 1
                    return min(10, max(1, 5 + (growth / 10)))
            except Exception as e:
                print(f"    ⚠️  DeFiLlama error: {e}")
        
        # Fallback: use market cap growth as proxy
        try:
            mc_change = coin_data.get("market_data", {}).get("market_cap_change_percentage_24h", 0)
            return min(10, max(1, 5 + (mc_change / 2)))
        except:
            return 5
    
    def _calculate_volume_growth(self, coin_data: Dict) -> int:
        """Calculate volume growth rate"""
        try:
            volume_change = coin_data.get("market_data", {}).get("total_volume", {}).get("usd", 0)
            market_cap = coin_data.get("market_data", {}).get("market_cap", {}).get("usd", 1)
            ratio = (volume_change / market_cap) * 100 if market_cap > 0 else 0
            
            # Score: high volume/mcap ratio = high activity
            return min(10, max(1, ratio * 2))
        except:
            return 5
    
    def _score_market_cap_rank(self, coin_data: Dict) -> int:
        """Score based on market cap rank"""
        try:
            rank = coin_data.get("market_cap_rank", 500)
            if rank <= 10:
                return 10
            elif rank <= 50:
                return 8
            elif rank <= 100:
                return 6
            elif rank <= 200:
                return 4
            else:
                return 2
        except:
            return 5
    
    def _estimate_staking_rate(self, config: Dict) -> int:
        """Estimate staking rate (manual input or default)"""
        print(f"\n    ℹ️  Check staking rate at: https://www.stakingrewards.com/")
        return self._prompt_manual_score(
            "Staking Rate",
            "What % of supply is staked? (10=>60%, 5=30%, 1=<10%)"
        )
    
    def _calculate_token_velocity(self, coin_data: Dict) -> int:
        """Calculate token velocity (lower is better)"""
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
        except:
            return 5
    
    def _estimate_fee_burn_rate(self, config: Dict) -> int:
        """Estimate fee burn rate (manual or default)"""
        return self._prompt_manual_score(
            "Fee Burn Rate",
            "What % of fees are burned? (10=>50%, 5=25%, 1=0%)"
        )
    
    def _estimate_inflation_rate(self, coin_data: Dict) -> int:
        """Estimate inflation rate"""
        # This would require historical supply data
        # For now, prompt user
        return self._prompt_manual_score(
            "Inflation Rate",
            "Annual inflation rate? (10=deflationary, 5=<5%, 1=>20%)"
        )
    
    def _estimate_supply_concentration(self) -> int:
        """Estimate supply concentration"""
        return self._prompt_manual_score(
            "Supply Concentration",
            "Top 100 holders % (excluding exchanges)? (10=<30%, 5=50%, 1=>70%)"
        )
    
    def _calculate_liquidity_depth(self, coin_data: Dict) -> int:
        """Calculate liquidity depth"""
        try:
            volume = coin_data.get("market_data", {}).get("total_volume", {}).get("usd", 0)
            if volume > 100_000_000:  # >$100M
                return 10
            elif volume > 50_000_000:
                return 8
            elif volume > 10_000_000:
                return 6
            elif volume > 1_000_000:
                return 4
            else:
                return 2
        except:
            return 5
    
    def _calculate_price_volatility(self, coin_data: Dict) -> int:
        """Calculate price volatility (lower is better)"""
        try:
            volatility = abs(coin_data.get("market_data", {}).get("price_change_percentage_30d", 0))
            
            # Lower volatility = higher score
            if volatility < 10:
                return 10
            elif volatility < 20:
                return 8
            elif volatility < 40:
                return 6
            elif volatility < 60:
                return 4
            else:
                return 2
        except:
            return 5
    
    def _prompt_manual_score(self, indicator_name: str, prompt: str) -> int:
        """Prompt user for manual score input"""
        while True:
            try:
                print(f"\n    ❓ {indicator_name}")
                print(f"       {prompt}")
                score = input("       Enter score (1-10) or press Enter for 5: ").strip()
                
                if score == "":
                    return 5
                
                score = int(score)
                if 1 <= score <= 10:
                    return score
                else:
                    print("       ⚠️  Score must be between 1 and 10")
            except ValueError:
                print("       ⚠️  Please enter a valid number")
            except KeyboardInterrupt:
                print("\n    ⚠️  Using default score of 5")
                return 5


def main():
    """Example usage"""
    print("=" * 60)
    print("FREE DATA COLLECTOR - Zero-Cost Model Validation")
    print("=" * 60)
    
    collector = FreeDataCollector()
    
    # Example projects for validation
    projects = [
        {
            "name": "Uniswap",
            "coingecko_id": "uniswap",
            "defillama_slug": "uniswap"
        },
        # Add more projects here
    ]
    
    results = []
    
    for project in projects:
        data = collector.collect_simplified_data(project)
        results.append({
            "project": project["name"],
            "data": data
        })
        
        # Save individual result
        output_file = f"{project['name'].lower()}_free_data.json"
        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"\n💾 Saved to {output_file}")
        
        print("\n" + "=" * 60)
    
    # Save all results
    with open("validation_dataset.json", 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\n✅ All data collected! Saved to validation_dataset.json")
    print("\nNext step: Run tokenomics_analyzer.py to analyze the data")


if __name__ == "__main__":
    main()
