#!/usr/bin/env python3
"""
End-to-End Workflow - 从数据收集到评估的完整流程
Complete workflow from free data collection to evaluation
"""

import json
import os
import sys
from typing import List, Dict

# 导入我们的模块
from free_data_collector import FreeDataCollector
from data_adapter import DataAdapter
from tokenomics_analyzer import TokenomicsAnalyzer


class EndToEndWorkflow:
    """端到端工作流：数据收集 -> 格式转换 -> 评估分析"""
    
    def __init__(self, coingecko_api_key: str = None):
        """初始化工作流"""
        self.collector = FreeDataCollector(coingecko_api_key)
        self.adapter = DataAdapter()
        self.analyzer = TokenomicsAnalyzer()
        
    def analyze_single_project(self, project_config: Dict, output_dir: str = "output") -> Dict:
        """
        分析单个项目的完整流程
        
        Args:
            project_config: {
                "name": "Uniswap",
                "coingecko_id": "uniswap",
                "defillama_slug": "uniswap"
            }
            output_dir: 输出目录
            
        Returns:
            分析结果字典
        """
        print("\n" + "=" * 70)
        print(f"🚀 开始分析项目: {project_config['name']}")
        print("=" * 70)
        
        # 步骤1: 收集免费数据
        print("\n📊 步骤 1/3: 收集免费数据...")
        simplified_data = self.collector.collect_simplified_data(project_config)
        
        # 保存简化数据
        os.makedirs(output_dir, exist_ok=True)
        simplified_file = os.path.join(output_dir, f"{project_config['name']}_simplified.json")
        with open(simplified_file, 'w') as f:
            json.dump(simplified_data, f, indent=2)
        print(f"   ✅ 简化数据已保存: {simplified_file}")
        
        # 步骤2: 转换为完整格式
        print("\n🔄 步骤 2/3: 转换数据格式...")
        full_data = self.adapter.convert_simplified_to_full(simplified_data)
        
        # 保存完整数据
        full_file = os.path.join(output_dir, f"{project_config['name']}_full.json")
        with open(full_file, 'w') as f:
            json.dump(full_data, f, indent=2)
        print(f"   ✅ 完整数据已保存: {full_file}")
        print(f"   📈 {len(simplified_data)} 个简化指标 -> {len(full_data)} 个完整指标")
        
        # 步骤3: 运行评估分析
        print("\n🔬 步骤 3/3: 运行评估分析...")
        result = self.analyzer.analyze(full_data)
        
        # 生成报告
        report_file = os.path.join(output_dir, f"{project_config['name']}_report.md")
        self.analyzer.generate_report(project_config['name'], report_file)
        print(f"   ✅ 分析报告已生成: {report_file}")
        
        # 生成可视化
        viz_file = os.path.join(output_dir, f"{project_config['name']}_analysis.png")
        self.analyzer.generate_visualization(project_config['name'], viz_file)
        print(f"   ✅ 可视化图表已生成: {viz_file}")
        
        # 打印结果摘要
        print("\n" + "=" * 70)
        print(f"📊 {project_config['name']} 评估结果")
        print("=" * 70)
        print(f"总分: {result['total_score']:.2f}/10")
        print(f"评级: {result['rating']}")
        print(f"\n维度得分:")
        for dim, score in result['dimension_scores'].items():
            dim_name = dim.replace('dimension_', '').replace('_', ' ').title()
            print(f"  - {dim_name}: {score:.2f}/10")
        print("=" * 70)
        
        return result
    
    def analyze_batch_projects(self, projects_config: List[Dict], output_dir: str = "output") -> List[Dict]:
        """
        批量分析多个项目
        
        Args:
            projects_config: 项目配置列表
            output_dir: 输出目录
            
        Returns:
            所有项目的分析结果列表
        """
        print("\n" + "=" * 70)
        print(f"🚀 批量分析 {len(projects_config)} 个项目")
        print("=" * 70)
        
        results = []
        
        for i, project_config in enumerate(projects_config, 1):
            print(f"\n[{i}/{len(projects_config)}] 分析项目: {project_config['name']}")
            
            try:
                result = self.analyze_single_project(project_config, output_dir)
                results.append({
                    "project": project_config['name'],
                    "success": True,
                    "result": result
                })
            except Exception as e:
                print(f"   ⚠️  分析失败: {e}")
                results.append({
                    "project": project_config['name'],
                    "success": False,
                    "error": str(e)
                })
        
        # 生成汇总报告
        self._generate_summary_report(results, output_dir)
        
        return results
    
    def _generate_summary_report(self, results: List[Dict], output_dir: str):
        """生成批量分析的汇总报告"""
        summary_file = os.path.join(output_dir, "batch_analysis_summary.md")
        
        with open(summary_file, 'w') as f:
            f.write("# 批量分析汇总报告\n\n")
            f.write(f"**分析时间**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**项目总数**: {len(results)}\n\n")
            
            # 成功/失败统计
            successful = sum(1 for r in results if r['success'])
            f.write(f"**成功分析**: {successful}/{len(results)}\n\n")
            
            # 排名表
            f.write("## 项目排名\n\n")
            f.write("| 排名 | 项目名称 | 总分 | 评级 |\n")
            f.write("|------|---------|------|------|\n")
            
            # 按总分排序
            sorted_results = sorted(
                [r for r in results if r['success']],
                key=lambda x: x['result']['total_score'],
                reverse=True
            )
            
            for rank, result in enumerate(sorted_results, 1):
                f.write(f"| {rank} | {result['project']} | "
                       f"{result['result']['total_score']:.2f} | "
                       f"{result['result']['rating']} |\n")
            
            # 失败的项目
            failed = [r for r in results if not r['success']]
            if failed:
                f.write("\n## 分析失败的项目\n\n")
                for result in failed:
                    f.write(f"- **{result['project']}**: {result['error']}\n")
        
        print(f"\n✅ 汇总报告已生成: {summary_file}")


def main():
    """主函数：演示端到端工作流"""
    import argparse
    
    parser = argparse.ArgumentParser(description="端到端代币经济学分析工作流")
    parser.add_argument("--config", type=str, help="项目配置文件 (JSON)")
    parser.add_argument("--output", type=str, default="output", help="输出目录")
    parser.add_argument("--api-key", type=str, help="CoinGecko API Key (可选)")
    
    args = parser.parse_args()
    
    # 初始化工作流
    workflow = EndToEndWorkflow(args.api_key or os.getenv("COINGECKO_API_KEY"))
    
    if args.config:
        # 从配置文件读取项目列表
        with open(args.config, 'r') as f:
            config_data = json.load(f)
        
        if isinstance(config_data, list):
            # 批量分析
            projects = config_data
        else:
            # 单个项目
            projects = [config_data]
        
        if len(projects) == 1:
            workflow.analyze_single_project(projects[0], args.output)
        else:
            workflow.analyze_batch_projects(projects, args.output)
    else:
        # 交互式模式
        print("\n" + "=" * 70)
        print("端到端代币经济学分析工作流")
        print("=" * 70)
        print("\n请输入项目信息：\n")
        
        name = input("项目名称 (如: Uniswap): ").strip()
        coingecko_id = input("CoinGecko ID (如: uniswap): ").strip()
        defillama_slug = input("DeFiLlama Slug (可选，按Enter跳过): ").strip() or None
        
        project_config = {
            "name": name,
            "coingecko_id": coingecko_id,
            "defillama_slug": defillama_slug
        }
        
        workflow.analyze_single_project(project_config, args.output)
    
    print("\n✅ 工作流完成！")
    print(f"📁 所有文件已保存到: {args.output}/")


if __name__ == "__main__":
    import pandas as pd
    main()
