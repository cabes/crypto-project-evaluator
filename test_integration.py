#!/usr/bin/env python3
"""
Integration Test - 测试完整的数据收集到评估流程
"""

import json
import os

# 模拟简化数据（避免实际API调用）
def create_mock_simplified_data():
    """创建模拟的简化数据"""
    return {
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

def test_integration():
    """测试完整集成流程"""
    from data_adapter import DataAdapter
    from tokenomics_analyzer import TokenomicsAnalyzer
    
    print("=" * 70)
    print("集成测试：数据收集 -> 格式转换 -> 评估分析")
    print("=" * 70)
    
    # 步骤1: 创建模拟的简化数据
    print("\n📊 步骤 1/3: 创建模拟简化数据...")
    simplified_data = create_mock_simplified_data()
    print(f"   ✅ 简化数据包含 {len(simplified_data)} 个指标")
    
    # 步骤2: 转换为完整格式
    print("\n🔄 步骤 2/3: 转换数据格式...")
    adapter = DataAdapter()
    full_data = adapter.convert_simplified_to_full(simplified_data)
    print(f"   ✅ 完整数据包含 {len(full_data)} 个指标")
    
    # 验证所有必需的指标都存在
    required_indicators = [
        'utility_strength', 'usage_frequency', 'substitutability_risk',
        'staking_ratio', 'avg_holding_period', 'lockup_mechanism', 'token_velocity',
        'value_capture_mechanism', 'revenue_tokenization_rate', 'fee_burn_rate', 'staking_yield',
        'inflation_rate', 'supply_concentration', 'vesting_schedule', 'burn_mint_equilibrium',
        'governance_participation', 'governance_economics_alignment', 'governance_decentralization',
        'dau_growth_rate', 'tvl_growth_rate', 'developer_activity', 'ecosystem_size',
        'liquidity_depth', 'price_volatility', 'market_cap_rank'
    ]
    
    missing = [ind for ind in required_indicators if ind not in full_data]
    if missing:
        print(f"   ⚠️  缺失指标: {missing}")
        return False
    else:
        print(f"   ✅ 所有 {len(required_indicators)} 个必需指标都已生成")
    
    # 步骤3: 运行评估分析
    print("\n🔬 步骤 3/3: 运行评估分析...")
    analyzer = TokenomicsAnalyzer()
    result = analyzer.analyze(full_data)
    
    print(f"   ✅ 分析完成")
    print(f"   📊 总分: {result['total_score']:.2f}/10")
    print(f"   🏆 评级: {result['rating']}")
    
    # 生成报告和可视化
    output_dir = "test_output"
    os.makedirs(output_dir, exist_ok=True)
    
    report_file = os.path.join(output_dir, "test_report.md")
    analyzer.generate_report("Integration Test Project", report_file)
    print(f"   ✅ 报告已生成: {report_file}")
    
    viz_file = os.path.join(output_dir, "test_visualization.png")
    analyzer.generate_visualization("Integration Test Project", viz_file)
    print(f"   ✅ 可视化已生成: {viz_file}")
    
    # 验证结果
    print("\n" + "=" * 70)
    print("验证结果")
    print("=" * 70)
    
    checks = []
    
    # 检查1: 总分在合理范围内
    if 0 <= result['total_score'] <= 10:
        checks.append(("✅", "总分在合理范围内 (0-10)"))
    else:
        checks.append(("❌", f"总分超出范围: {result['total_score']}"))
    
    # 检查2: 所有维度得分都存在
    if len(result['dimension_scores']) == 7:
        checks.append(("✅", "所有7个维度得分都已计算"))
    else:
        checks.append(("❌", f"维度得分数量错误: {len(result['dimension_scores'])}"))
    
    # 检查3: 评级正确分配
    if result['rating'] in ["优秀 (Excellent)", "良好 (Good)", "较差 (Poor)"]:
        checks.append(("✅", f"评级正确分配: {result['rating']}"))
    else:
        checks.append(("❌", f"评级错误: {result['rating']}"))
    
    # 检查4: 文件已生成
    if os.path.exists(report_file) and os.path.exists(viz_file):
        checks.append(("✅", "报告和可视化文件已生成"))
    else:
        checks.append(("❌", "文件生成失败"))
    
    for status, message in checks:
        print(f"{status} {message}")
    
    # 最终结果
    all_passed = all(status == "✅" for status, _ in checks)
    
    print("\n" + "=" * 70)
    if all_passed:
        print("🎉 集成测试通过！所有组件协同工作正常。")
    else:
        print("⚠️  集成测试失败，请检查上述错误。")
    print("=" * 70)
    
    return all_passed

if __name__ == "__main__":
    success = test_integration()
    exit(0 if success else 1)
