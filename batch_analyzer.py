#!/usr/bin/env python3
"""
批量项目分析模块
用于同时分析多个项目并生成对比报告
"""

import json
import pandas as pd
from tokenomics_analyzer import TokenomicsAnalyzer
import matplotlib.pyplot as plt
import matplotlib
import numpy as np

# 设置中文字体
matplotlib.rcParams['font.family'] = 'Noto Sans CJK SC'
matplotlib.rcParams['axes.unicode_minus'] = False


class BatchAnalyzer:
    """批量分析器"""
    
    def __init__(self):
        self.projects = []
        self.results = []
        
    def load_projects_from_json(self, json_file):
        """
        从JSON文件加载多个项目
        
        Args:
            json_file: JSON文件路径
            
        JSON格式示例:
        {
            "projects": [
                {
                    "name": "Project A",
                    "data": {...}
                },
                {
                    "name": "Project B",
                    "data": {...}
                }
            ]
        }
        """
        with open(json_file, 'r', encoding='utf-8') as f:
            content = json.load(f)
            self.projects = content.get('projects', [])
        
        print(f"✓ 已加载 {len(self.projects)} 个项目")
        
    def analyze_all(self):
        """分析所有项目"""
        print("\n开始批量分析...")
        
        for i, project in enumerate(self.projects, 1):
            name = project.get('name', f'Project {i}')
            data = project.get('data', {})
            
            print(f"\n[{i}/{len(self.projects)}] 分析 {name}...")
            
            analyzer = TokenomicsAnalyzer()
            result = analyzer.analyze(data)
            
            self.results.append({
                'name': name,
                'total_score': result['total_score'],
                'rating': result['rating'],
                'dimension_scores': result['dimension_scores'],
                'analyzer': analyzer  # 保存分析器实例用于后续报告生成
            })
            
            print(f"  总分: {result['total_score']:.2f} | 评级: {result['rating']}")
        
        print("\n✓ 批量分析完成！")
        
    def generate_comparison_report(self, output_path='comparison_report.md'):
        """生成对比报告"""
        if not self.results:
            print("错误: 没有分析结果")
            return
        
        # 按总分排序
        sorted_results = sorted(self.results, key=lambda x: x['total_score'], reverse=True)
        
        report = f"""# 项目对比分析报告

**分析项目数**: {len(self.results)}
**生成时间**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 综合排名

| 排名 | 项目名称 | 总分 | 评级 |
|---|---|---|---|
"""
        
        for i, result in enumerate(sorted_results, 1):
            report += f"| {i} | {result['name']} | {result['total_score']:.2f} | {result['rating']} |\n"
        
        report += "\n---\n\n## 各维度得分对比\n\n"
        
        # 创建维度对比表
        dimension_names = {
            'dimension_1_utility': '实用性需求',
            'dimension_2_velocity': '速度控制',
            'dimension_3_value': '价值捕获',
            'dimension_4_supply': '供应模型',
            'dimension_5_governance': '治理质量',
            'dimension_6_network': '网络效应',
            'dimension_7_market': '市场表现',
        }
        
        report += "| 维度 | " + " | ".join([r['name'] for r in sorted_results]) + " |\n"
        report += "|---|" + "|".join(['---'] * len(sorted_results)) + "|\n"
        
        for dim_key, dim_name in dimension_names.items():
            scores = [f"{r['dimension_scores'][dim_key]:.2f}" for r in sorted_results]
            report += f"| {dim_name} | " + " | ".join(scores) + " |\n"
        
        report += "\n---\n\n## 推荐投资顺序\n\n"
        
        excellent = [r for r in sorted_results if r['total_score'] >= 7.5]
        good = [r for r in sorted_results if 5.0 <= r['total_score'] < 7.5]
        poor = [r for r in sorted_results if r['total_score'] < 5.0]
        
        if excellent:
            report += "### 🌟 优秀项目（强烈推荐）\n\n"
            for r in excellent:
                report += f"- **{r['name']}** (得分: {r['total_score']:.2f})\n"
            report += "\n"
        
        if good:
            report += "### ✅ 良好项目（可考虑）\n\n"
            for r in good:
                report += f"- **{r['name']}** (得分: {r['total_score']:.2f})\n"
            report += "\n"
        
        if poor:
            report += "### ⚠️ 较差项目（不推荐）\n\n"
            for r in poor:
                report += f"- **{r['name']}** (得分: {r['total_score']:.2f})\n"
            report += "\n"
        
        report += """---

## 分析说明

本对比报告基于代币经济学评估框架的7个核心维度，对所有项目进行了系统性评估。评分标准如下：

- **优秀 (≥7.5)**: 代币经济学设计优秀，具备非常高的成功潜力
- **良好 (5.0-7.5)**: 具备一定的成功潜力，但存在一些需要改进的地方
- **较差 (<5.0)**: 存在重大缺陷，成功潜力较低

建议优先关注"优秀"类别的项目，并深入研究其白皮书和技术文档。

---

**免责声明**: 本报告仅供参考，不构成投资建议。
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✓ 对比报告已生成: {output_path}")
        return output_path
    
    def generate_comparison_visualization(self, output_path='comparison_chart.png'):
        """生成对比可视化"""
        if not self.results:
            print("错误: 没有分析结果")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(18, 14))
        
        # 按总分排序
        sorted_results = sorted(self.results, key=lambda x: x['total_score'], reverse=True)
        project_names = [r['name'] for r in sorted_results]
        total_scores = [r['total_score'] for r in sorted_results]
        
        # 子图1：总分对比柱状图
        ax1 = axes[0, 0]
        colors = ['green' if s >= 7.5 else 'orange' if s >= 5.0 else 'red' for s in total_scores]
        bars = ax1.barh(project_names, total_scores, color=colors, alpha=0.7)
        ax1.set_xlabel('总分', fontsize=12)
        ax1.set_title('项目总分对比', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3, axis='x')
        ax1.axvline(x=7.5, color='green', linestyle='--', linewidth=1, label='优秀线 (7.5)')
        ax1.axvline(x=5.0, color='orange', linestyle='--', linewidth=1, label='良好线 (5.0)')
        ax1.legend()
        
        # 在柱状图上添加数值标签
        for bar, score in zip(bars, total_scores):
            width = bar.get_width()
            ax1.text(width, bar.get_y() + bar.get_height()/2, 
                    f' {score:.2f}', ha='left', va='center', fontsize=10, fontweight='bold')
        
        # 子图2：各维度得分热力图
        ax2 = axes[0, 1]
        
        dimension_names_short = ['实用性', '速度', '价值', '供应', '治理', '网络', '市场']
        dimension_keys = ['dimension_1_utility', 'dimension_2_velocity', 'dimension_3_value',
                         'dimension_4_supply', 'dimension_5_governance', 'dimension_6_network',
                         'dimension_7_market']
        
        heatmap_data = []
        for result in sorted_results:
            row = [result['dimension_scores'][key] for key in dimension_keys]
            heatmap_data.append(row)
        
        im = ax2.imshow(heatmap_data, cmap='RdYlGn', aspect='auto', vmin=0, vmax=10)
        ax2.set_xticks(np.arange(len(dimension_names_short)))
        ax2.set_yticks(np.arange(len(project_names)))
        ax2.set_xticklabels(dimension_names_short, fontsize=10)
        ax2.set_yticklabels(project_names, fontsize=10)
        ax2.set_title('各维度得分热力图', fontsize=14, fontweight='bold')
        
        # 添加数值标签
        for i in range(len(project_names)):
            for j in range(len(dimension_names_short)):
                text = ax2.text(j, i, f'{heatmap_data[i][j]:.1f}',
                               ha="center", va="center", color="black", fontsize=9)
        
        plt.colorbar(im, ax=ax2, label='得分')
        
        # 子图3：维度平均得分雷达图
        ax3 = plt.subplot(223, projection='polar')
        
        # 计算各维度的平均得分
        avg_scores = []
        for key in dimension_keys:
            avg = np.mean([r['dimension_scores'][key] for r in sorted_results])
            avg_scores.append(avg)
        
        angles = np.linspace(0, 2 * np.pi, len(dimension_names_short), endpoint=False).tolist()
        avg_scores_plot = avg_scores + [avg_scores[0]]
        angles_plot = angles + [angles[0]]
        
        ax3.plot(angles_plot, avg_scores_plot, 'o-', linewidth=2, color='blue', label='平均得分')
        ax3.fill(angles_plot, avg_scores_plot, alpha=0.25, color='blue')
        ax3.set_xticks(angles)
        ax3.set_xticklabels(dimension_names_short, fontsize=11)
        ax3.set_ylim(0, 10)
        ax3.set_yticks([2, 4, 6, 8, 10])
        ax3.set_yticklabels(['2', '4', '6', '8', '10'], fontsize=9)
        ax3.grid(True)
        ax3.set_title('各维度平均得分', fontsize=14, fontweight='bold', pad=20)
        
        # 子图4：评级分布饼图
        ax4 = axes[1, 1]
        
        rating_counts = {}
        for r in self.results:
            rating = r['rating']
            rating_counts[rating] = rating_counts.get(rating, 0) + 1
        
        labels = list(rating_counts.keys())
        sizes = list(rating_counts.values())
        colors_pie = ['green' if '优秀' in l else 'orange' if '良好' in l else 'red' for l in labels]
        
        wedges, texts, autotexts = ax4.pie(sizes, labels=labels, colors=colors_pie, autopct='%1.1f%%',
                                            startangle=90, textprops={'fontsize': 11})
        ax4.set_title('项目评级分布', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"✓ 对比可视化已生成: {output_path}")
        return output_path
    
    def export_to_csv(self, output_path='batch_results.csv'):
        """导出结果到CSV"""
        if not self.results:
            print("错误: 没有分析结果")
            return
        
        rows = []
        for result in self.results:
            row = {
                '项目名称': result['name'],
                '总分': result['total_score'],
                '评级': result['rating'],
            }
            # 添加各维度得分
            dimension_names = {
                'dimension_1_utility': '实用性需求',
                'dimension_2_velocity': '速度控制',
                'dimension_3_value': '价值捕获',
                'dimension_4_supply': '供应模型',
                'dimension_5_governance': '治理质量',
                'dimension_6_network': '网络效应',
                'dimension_7_market': '市场表现',
            }
            for key, name in dimension_names.items():
                row[name] = result['dimension_scores'][key]
            
            rows.append(row)
        
        df = pd.DataFrame(rows)
        df = df.sort_values('总分', ascending=False)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        
        print(f"✓ 结果已导出到CSV: {output_path}")
        return output_path


def main():
    """主函数"""
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python batch_analyzer.py <projects.json>")
        print("\n示例JSON格式:")
        print("""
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
        """)
        return
    
    json_file = sys.argv[1]
    
    print("=" * 80)
    print("批量项目分析器")
    print("=" * 80)
    
    # 创建批量分析器
    batch = BatchAnalyzer()
    
    # 加载项目
    batch.load_projects_from_json(json_file)
    
    # 分析所有项目
    batch.analyze_all()
    
    # 生成对比报告
    batch.generate_comparison_report()
    
    # 生成可视化
    batch.generate_comparison_visualization()
    
    # 导出CSV
    batch.export_to_csv()
    
    print("\n" + "=" * 80)
    print("批量分析完成！")
    print("=" * 80)


if __name__ == "__main__":
    main()
