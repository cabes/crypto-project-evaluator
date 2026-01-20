#!/usr/bin/env python3
"""
Data Adapter - 将简化的15指标数据转换为完整的27指标格式
Converts simplified 15-indicator data to full 27-indicator format for evaluation
"""

from typing import Dict


class DataAdapter:
    """适配器：将免费数据收集器的输出转换为评估器所需的格式"""
    
    # 简化指标到完整指标的映射
    INDICATOR_MAPPING = {
        # 简化版 -> 完整版（可能是多个）
        "utility_strength": ["utility_strength"],
        "usage_frequency": ["usage_frequency"],
        "staking_rate": ["staking_ratio"],  # 需要转换：百分比 -> 0-100
        "token_velocity": ["token_velocity"],
        "value_capture_mechanism": ["value_capture_mechanism"],
        "fee_burn_rate": ["fee_burn_rate"],  # 需要转换：1-10 -> 0-100
        "inflation_rate": ["inflation_rate"],  # 需要转换：1-10 -> 实际百分比
        "supply_concentration": ["supply_concentration"],  # 需要转换：1-10 -> 0-100
        "governance_participation": ["governance_participation"],  # 需要转换：1-10 -> 0-30
        "incentive_alignment": ["governance_economics_alignment"],
        "liquidity_depth": ["liquidity_depth"],
        "price_volatility": ["price_volatility"],
        "tvl_growth": ["tvl_growth_rate"],  # 需要转换：1-10 -> 实际百分比
        "volume_growth": ["dau_growth_rate"],  # 使用交易量增长作为DAU增长的代理
        "market_cap_rank": ["market_cap_rank"],  # 需要转换：1-10 -> 实际排名
    }
    
    @staticmethod
    def convert_simplified_to_full(simplified_data: Dict) -> Dict:
        """
        将简化的15指标数据转换为完整的27指标数据
        
        Args:
            simplified_data: 来自 free_data_collector.py 的数据
            
        Returns:
            完整的27指标数据字典
        """
        full_data = {}
        
        # 1. 直接映射的指标
        direct_mappings = {
            "utility_strength": simplified_data.get("utility_strength", 5),
            "usage_frequency": simplified_data.get("usage_frequency", 5),
            "value_capture_mechanism": simplified_data.get("value_capture_mechanism", 5),
            "liquidity_depth": simplified_data.get("liquidity_depth", 5),
            "governance_economics_alignment": simplified_data.get("incentive_alignment", 5),
        }
        full_data.update(direct_mappings)
        
        # 2. 需要转换的指标
        
        # staking_rate (1-10) -> staking_ratio (0-100百分比)
        staking_score = simplified_data.get("staking_rate", 5)
        full_data["staking_ratio"] = DataAdapter._score_to_percentage(staking_score, max_val=70)
        
        # fee_burn_rate (1-10) -> fee_burn_rate (0-100百分比)
        burn_score = simplified_data.get("fee_burn_rate", 5)
        full_data["fee_burn_rate"] = DataAdapter._score_to_percentage(burn_score, max_val=50)
        
        # inflation_rate (1-10, 10=deflationary) -> inflation_rate (实际百分比，负数=通缩)
        inflation_score = simplified_data.get("inflation_rate", 5)
        full_data["inflation_rate"] = DataAdapter._score_to_inflation(inflation_score)
        
        # supply_concentration (1-10, 10=low concentration) -> supply_concentration (0-100百分比)
        concentration_score = simplified_data.get("supply_concentration", 5)
        full_data["supply_concentration"] = DataAdapter._score_to_concentration(concentration_score)
        
        # governance_participation (1-10) -> governance_participation (0-30百分比)
        gov_score = simplified_data.get("governance_participation", 5)
        full_data["governance_participation"] = DataAdapter._score_to_percentage(gov_score, max_val=25)
        
        # price_volatility (1-10, 10=low volatility) -> price_volatility (实际波动率)
        volatility_score = simplified_data.get("price_volatility", 5)
        full_data["price_volatility"] = DataAdapter._score_to_volatility(volatility_score)
        
        # tvl_growth (1-10) -> tvl_growth_rate (实际百分比)
        tvl_score = simplified_data.get("tvl_growth", 5)
        full_data["tvl_growth_rate"] = DataAdapter._score_to_growth_rate(tvl_score)
        
        # volume_growth (1-10) -> dau_growth_rate (实际百分比，作为代理)
        volume_score = simplified_data.get("volume_growth", 5)
        full_data["dau_growth_rate"] = DataAdapter._score_to_growth_rate(volume_score)
        
        # market_cap_rank (1-10) -> market_cap_rank (实际排名)
        rank_score = simplified_data.get("market_cap_rank", 5)
        full_data["market_cap_rank"] = DataAdapter._score_to_rank(rank_score)
        
        # token_velocity (1-10, 10=low velocity) -> token_velocity (实际速度)
        velocity_score = simplified_data.get("token_velocity", 5)
        full_data["token_velocity"] = DataAdapter._score_to_velocity(velocity_score)
        
        # 3. 缺失指标的合理默认值
        defaults = {
            # 实用性维度
            "substitutability_risk": 5,  # 中等替代风险
            
            # 速度控制维度
            "avg_holding_period": 5,  # 中等持有期
            "lockup_mechanism": full_data["staking_ratio"] / 10,  # 基于质押率估算
            
            # 价值捕获维度
            "revenue_tokenization_rate": full_data["fee_burn_rate"],  # 使用燃烧率作为代理
            "staking_yield": full_data["staking_ratio"] / 5,  # 基于质押率估算收益
            
            # 供应模型维度
            "vesting_schedule": 5,  # 假设中等解锁计划
            "burn_mint_equilibrium": 1.0 if full_data["inflation_rate"] < 0 else 0.5,
            
            # 治理维度
            "governance_decentralization": full_data["governance_participation"] / 3,  # 基于参与率估算
            
            # 网络效应维度
            "developer_activity": 5,  # 中等开发活跃度
            "ecosystem_size": DataAdapter._rank_to_ecosystem_size(full_data["market_cap_rank"]),
        }
        full_data.update(defaults)
        
        return full_data
    
    @staticmethod
    def _score_to_percentage(score: float, max_val: float = 100) -> float:
        """将1-10分数转换为百分比"""
        return (score / 10) * max_val
    
    @staticmethod
    def _score_to_inflation(score: float) -> float:
        """
        将通胀评分转换为实际通胀率
        10 = 通缩(-2%)
        5 = 低通胀(5%)
        1 = 高通胀(20%)
        """
        if score >= 9:
            return -2.0
        elif score >= 7:
            return 2.0
        elif score >= 5:
            return 5.0
        elif score >= 3:
            return 10.0
        else:
            return 20.0
    
    @staticmethod
    def _score_to_concentration(score: float) -> float:
        """
        将集中度评分转换为实际百分比
        10 = 低集中度(30%)
        5 = 中等集中度(50%)
        1 = 高集中度(70%)
        """
        return 80 - (score * 5)
    
    @staticmethod
    def _score_to_volatility(score: float) -> float:
        """
        将波动性评分转换为实际波动率
        10 = 低波动(5%)
        5 = 中等波动(20%)
        1 = 高波动(60%)
        """
        return 65 - (score * 6)
    
    @staticmethod
    def _score_to_growth_rate(score: float) -> float:
        """
        将增长评分转换为实际增长率
        10 = 高增长(50%)
        5 = 中等增长(15%)
        1 = 负增长(-10%)
        """
        return -10 + (score * 6)
    
    @staticmethod
    def _score_to_rank(score: float) -> int:
        """
        将排名评分转换为实际排名
        10 = Top 10
        8 = Top 50
        6 = Top 100
        4 = Top 200
        2 = Top 500
        1 = >500
        """
        if score >= 9:
            return 10
        elif score >= 7:
            return 50
        elif score >= 5:
            return 100
        elif score >= 3:
            return 200
        else:
            return 500
    
    @staticmethod
    def _score_to_velocity(score: float) -> float:
        """
        将速度评分转换为实际速度
        10 = 极低速度(0.01)
        5 = 中等速度(0.1)
        1 = 高速度(0.3)
        """
        return 0.32 - (score * 0.03)
    
    @staticmethod
    def _rank_to_ecosystem_size(rank: int) -> float:
        """根据市值排名估算生态系统规模"""
        if rank <= 20:
            return 9
        elif rank <= 50:
            return 7
        elif rank <= 100:
            return 5
        elif rank <= 200:
            return 3
        else:
            return 1


def main():
    """测试适配器"""
    # 模拟简化数据
    simplified_data = {
        "utility_strength": 8,
        "usage_frequency": 7,
        "staking_rate": 6,
        "token_velocity": 8,
        "value_capture_mechanism": 9,
        "fee_burn_rate": 7,
        "inflation_rate": 8,
        "supply_concentration": 7,
        "governance_participation": 5,
        "incentive_alignment": 8,
        "liquidity_depth": 9,
        "price_volatility": 7,
        "tvl_growth": 8,
        "volume_growth": 7,
        "market_cap_rank": 9
    }
    
    print("简化数据 (15 指标):")
    print(json.dumps(simplified_data, indent=2))
    
    print("\n转换后的完整数据 (27 指标):")
    full_data = DataAdapter.convert_simplified_to_full(simplified_data)
    print(json.dumps(full_data, indent=2))
    
    print(f"\n✅ 成功转换 {len(simplified_data)} 个简化指标 -> {len(full_data)} 个完整指标")


if __name__ == "__main__":
    import json
    main()
