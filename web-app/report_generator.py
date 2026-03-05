"""
报告生成模块
生成 Markdown 和 HTML 格式的分析报告
"""

import os
from typing import Dict, List
from datetime import datetime
import markdown


class ReportGenerator:
    """报告生成器"""
    
    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_markdown(self, analysis_data: Dict) -> str:
        """
        生成 Markdown 格式报告
        
        Args:
            analysis_data: 分析数据
            
        Returns:
            Markdown 内容
        """
        md_content = f"""# {analysis_data.get('company_name', '公司')}（{analysis_data.get('stock_code', '')}）深度分析报告

**报告日期**：{analysis_data.get('analysis_date', datetime.now().strftime("%Y年%m月%d日"))}  
**分析师**：三维合一顶级投资分析师  
**数据来源**：网络公开数据、公司财报

---

## 第一步：身份穿透与定性

### 公司本质

> [公司本质描述]

**一句话定性**：[定性描述]

### 核心财务数据概览

| 指标 | 数值 | 同比变化 | 数据来源 | 报告日期 |
|------|------|----------|----------|----------|
| 营业总收入 | - | - | - | - |
| 归母净利润 | - | - | - | - |
| 毛利率 | - | - | - | - |
| 资产负债率 | - | - | - | - |

---

## 第二步：三维深度辩论

### 一、【芒格视角】评估护城河、管理层诚信、估值安全边际

> [芒格视角总结]

#### 1. 护城河分析

| 护城河类型 | 评估 | 证据 |
|------------|------|------|
| 技术壁垒 | - | - |
| 资源优势 | - | - |
| 客户粘性 | - | - |
| 成本优势 | - | - |

#### 2. 估值安全边际

| 估值指标 | 数值 | 数据来源 | 日期 |
|----------|------|----------|------|
| 股价 | - | - | - |
| 市盈率 | - | - | - |
| 市净率 | - | - | - |

### 二、【产业专家视角】拆解物理瓶颈、供需缺口、成本曲线位置

> [产业专家视角总结]

### 三、【审计专家视角】排查关联交易、资金流向、资产质量

> [审计专家视角总结]

---

## 第三步：综合评级与策略

### 最终得分：X分（满分 10 分）

| 评估维度 | 得分 | 说明 |
|----------|------|------|
| 盈利能力 | - | - |
| 护城河 | - | - |
| 成长性 | - | - |
| 估值 | - | - |
| 风险管理 | - | - |

### 芒格的决定：[买入/卖出/持有/太难了]

### 核心理由

1. [理由 1]
2. [理由 2]
3. [理由 3]

---

## 风险提示

| 风险类型 | 说明 | 应对策略 |
|----------|------|----------|
| - | - | - |

---

## 数据来源汇总

| 数据类型 | 来源 | 说明 |
|----------|------|------|
| 财务数据 | - | - |
| 行业数据 | - | - |

---

**免责声明**：本报告仅供参考，不构成任何投资建议。投资有风险，入市需谨慎。  
**报告完成日期**：{datetime.now().strftime("%Y年%m月%d日")} | **分析师**：三维合一顶级投资分析师
"""
        return md_content
    
    def generate_html(self, analysis_data: Dict, markdown_content: str) -> str:
        """
        生成 HTML 格式报告
        
        Args:
            analysis_data: 分析数据
            markdown_content: Markdown 内容
            
        Returns:
            HTML 内容
        """
        # 将 Markdown 转换为 HTML
        html_body = markdown.markdown(markdown_content, extensions=['tables', 'fenced_code'])
        
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{analysis_data.get('company_name', '公司')}（{analysis_data.get('stock_code', '')}）深度分析报告</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif;
            line-height: 1.8;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: #fff;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            text-align: center;
            color: #2c3e50;
            font-size: 28px;
            margin-bottom: 10px;
            border-bottom: 3px solid #3498db;
            padding-bottom: 15px;
        }}
        h2 {{
            color: #2980b9;
            font-size: 22px;
            margin: 30px 0 20px 0;
            padding-left: 15px;
            border-left: 4px solid #3498db;
        }}
        h3 {{
            color: #34495e;
            font-size: 18px;
            margin: 25px 0 15px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 14px;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        blockquote {{
            background-color: #ecf0f1;
            border-left: 4px solid #3498db;
            padding: 15px 20px;
            margin: 20px 0;
            font-style: italic;
        }}
        .report-info {{
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 30px;
            font-size: 14px;
        }}
        .chart-container {{
            margin: 30px 0;
            background-color: #fff;
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{analysis_data.get('company_name', '公司')}（{analysis_data.get('stock_code', '')}）深度分析报告</h1>
        <div class="report-info">
            <strong>报告日期</strong>：{analysis_data.get('analysis_date', datetime.now().strftime("%Y年%m月%d日"))} | 
            <strong>分析师</strong>：三维合一顶级投资分析师
        </div>
        
        {html_body}
    </div>
</body>
</html>
"""
        return html_content
    
    def save_report(self, content: str, filename: str, file_type: str = "md") -> str:
        """
        保存报告文件
        
        Args:
            content: 报告内容
            filename: 文件名
            file_type: 文件类型 (md/html)
            
        Returns:
            文件路径
        """
        filepath = os.path.join(self.output_dir, f"{filename}.{file_type}")
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filepath
    
    def generate_both_formats(self, analysis_data: Dict) -> Dict[str, str]:
        """
        同时生成 Markdown 和 HTML 格式
        
        Args:
            analysis_data: 分析数据
            
        Returns:
            文件路径字典
        """
        # 生成 Markdown
        md_content = self.generate_markdown(analysis_data)
        md_path = self.save_report(
            md_content, 
            f"{analysis_data.get('company_name', '公司')}_分析报告",
            "md"
        )
        
        # 生成 HTML
        html_content = self.generate_html(analysis_data, md_content)
        html_path = self.save_report(
            html_content,
            f"{analysis_data.get('company_name', '公司')}_分析报告",
            "html"
        )
        
        return {
            "markdown": md_path,
            "html": html_path
        }
