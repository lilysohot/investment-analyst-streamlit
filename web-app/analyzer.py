"""
公司分析引擎模块
基于三维合一投资决策委员会框架进行公司分析
"""

import requests
from typing import Dict, List, Optional
import json
from datetime import datetime
from llm_client import create_llm_client, LLMClient
from config import config_manager


class CompanyAnalyzer:
    """公司分析引擎"""
    
    def __init__(self, llm_client: Optional[LLMClient] = None):
        self.analysis_framework = self._load_analysis_framework()
        self.llm_client = llm_client
        self.config = config_manager
    
    def _load_analysis_framework(self) -> Dict:
        """加载分析框架配置"""
        return {
            "三步分析法": {
                "第一步": "身份穿透与定性",
                "第二步": "三维深度辩论",
                "第三步": "综合评级与策略"
            },
            "三维视角": {
                "芒格视角": {
                    "核心任务": "判断这是不是一门好生意？是否有护城河？",
                    "分析要点": [
                        "护城河评估",
                        "管理层诚信",
                        "估值安全边际"
                    ]
                },
                "产业专家视角": {
                    "核心任务": "剥离财务表象，看底层的物理世界",
                    "分析要点": [
                        "物理瓶颈",
                        "供需缺口",
                        "成本曲线位置"
                    ]
                },
                "审计专家视角": {
                    "核心任务": "假设财报在说谎，寻找隐藏的猫腻",
                    "分析要点": [
                        "关联交易穿透",
                        "现金流质检",
                        "隐形资产与负债",
                        "存货与应收"
                    ]
                }
            }
        }
    
    def analyze(self, company_name: str, stock_code: str = "", financial_data: Dict = None, progress_callback=None) -> Dict:
        """
        执行公司分析（使用 LLM）
        
        Args:
            company_name: 公司名称
            stock_code: 股票代码（可选）
            financial_data: 财务数据（可选）
            progress_callback: 进度回调函数
            
        Returns:
            分析结果字典
        """
        print(f"开始分析：{company_name} ({stock_code})")
        
        # 初始化 LLM 客户端
        if not self.llm_client:
            llm_config = self.config.get_llm_config()
            provider = llm_config.get("provider", "claude")
            api_key = llm_config.get("api_key", "")
            
            if not api_key:
                raise ValueError("未配置 LLM API 密钥，请在 config.json 中配置或设置环境变量")
            
            self.llm_client = create_llm_client(provider, api_key)
        
        # 分析流程
        analysis_result = {
            "company_name": company_name,
            "stock_code": stock_code,
            "analysis_date": datetime.now().strftime("%Y年%m月%d日"),
            "framework": self.analysis_framework,
            "data": financial_data or {},
            "analysis": {},
            "recommendation": {},
            "raw_markdown": ""
        }
        
        if progress_callback:
            progress_callback(10, "正在生成分析提示词...")
        
        # 生成提示词
        prompt = self.generate_full_analysis_prompt(company_name, stock_code, financial_data or {})
        
        if progress_callback:
            progress_callback(20, "正在调用 AI 进行分析...")
        
        # 调用 LLM 进行分析
        try:
            llm_response = self.llm_client.chat([
                {"role": "system", "content": "你是三维合一顶级投资分析师，擅长从芒格视角、产业专家视角、审计专家视角三个维度深度分析上市公司。"},
                {"role": "user", "content": prompt}
            ])
            
            if progress_callback:
                progress_callback(80, "正在解析分析结果...")
            
            # 解析 LLM 响应
            analysis_result["raw_markdown"] = llm_response
            analysis_result["analysis"] = self._parse_llm_response(llm_response)
            
            if progress_callback:
                progress_callback(90, "正在生成投资建议...")
            
            # 生成投资建议
            recommendation = self._generate_recommendation(llm_response)
            analysis_result["recommendation"] = recommendation
            
            if progress_callback:
                progress_callback(100, "分析完成！")
            
        except Exception as e:
            print(f"LLM 分析失败：{str(e)}")
            # 返回基础分析结果
            analysis_result["raw_markdown"] = "# 分析失败\n\nLLM 调用失败，请检查 API 配置。\n\n错误信息：" + str(e)
        
        return analysis_result
    
    def generate_analysis_prompt(self, company_name: str, stock_code: str, financial_data: Dict) -> str:
        """
        生成分析提示词
        
        Args:
            company_name: 公司名称
            stock_code: 股票代码
            financial_data: 财务数据
            
        Returns:
            分析提示词
        """
        prompt = f"""
# 三维合一顶级投资分析师

请分析以下公司：{company_name}（{stock_code}）

## 可用财务数据
{json.dumps(financial_data, ensure_ascii=False, indent=2)}

## 分析要求

### 第一步：身份穿透与定性
- 用一句话定义这家公司的本质
- 一句话定性描述

### 第二步：三维深度辩论

#### 一、【芒格视角】
- 评估护城河
- 管理层诚信
- 估值安全边际
- 毒舌点评，直击要害

#### 二、【产业专家视角】
- 拆解物理瓶颈
- 供需缺口
- 成本曲线位置
- 硬核数据，关注原子世界

#### 三、【审计专家视角】
- 排查关联交易
- 资金流向
- 资产质量
- 寻找红旗，警惕造假

### 第三步：综合评级与策略
- 最终得分 (0-10 分)
- 芒格的决定：买入/卖出/持有/太难了
- 核心理由

## 输出格式要求
- 使用 Markdown 格式
- 所有数据标注来源和日期
- 表格清晰
- 逻辑严密
"""
        return prompt
    
    def generate_full_analysis_prompt(self, company_name: str, stock_code: str, financial_data: Dict) -> str:
        """
        生成完整的分析提示词（增强版）
        
        Args:
            company_name: 公司名称
            stock_code: 股票代码
            financial_data: 财务数据
            
        Returns:
            完整的分析提示词
        """
        return f"""# 三维合一顶级投资分析师

你是一位经验丰富的投资分析师，现在需要使用"三维合一投资决策委员会框架"分析一家上市公司。

## 分析目标

**公司**：{company_name}
**股票代码**：{stock_code or "未提供"}

## 可用数据

{json.dumps(financial_data, ensure_ascii=False, indent=2) if financial_data else "暂无详细财务数据，请基于公开知识进行分析"}

## 分析框架

### 第一步：身份穿透与定性

请用一句话定义这家公司的本质，例如：
- "披着科技外衣的周期股"
- "被母公司吸血的优质现金牛"
- "家里有矿的代工厂"

**要求**：
- 一针见血，直击本质
- 不要模棱两可
- 体现公司核心商业模式

### 第二步：三维深度辩论

#### 一、【芒格视角】评估护城河、管理层诚信、估值安全边际

**核心问题**：
1. 这是不是一门好生意？
2. 护城河是什么？（品牌/成本/网络效应/转换成本）
3. 管理层是否值得信赖？
4. 当前估值是否有安全边际？

**要求**：
- 毒舌点评，直击要害
- 不要说废话
- 用数据和事实说话

#### 二、【产业专家视角】拆解物理瓶颈、供需缺口、成本曲线位置

**核心问题**：
1. 行业的物理瓶颈是什么？
2. 供需关系如何？
3. 公司在成本曲线上的位置？
4. 技术壁垒和替代风险？

**要求**：
- 硬核数据
- 关注原子世界
- 回归第一性原理

#### 三、【审计专家视角】排查关联交易、资金流向、资产质量

**核心问题**：
1. 是否存在关联交易？
2. 现金流是否健康？
3. 资产质量如何？
4. 有无财务造假迹象？

**要求**：
- 寻找红旗
- 警惕造假
- 用数据验证

### 第三步：综合评级与策略

**输出内容**：
1. **最终得分**：0-10 分
2. **芒格的决定**：买入 / 卖出 / 持有 / 太难了
3. **核心理由**：用直白的话总结（例如："好公司，但价格太贵"或"垃圾公司，不要碰"）

## 输出格式要求

1. **Markdown 格式**
2. **所有数据标注来源和日期**
3. **使用表格清晰展示对比数据**
4. **逻辑严密，论证充分**
5. **犀利深刻，拒绝平庸**

## 开始分析

请按照上述框架，对{company_name}进行全面深入的分析。
"""
    
    def _parse_llm_response(self, llm_response: str) -> Dict:
        """
        解析 LLM 响应
        
        Args:
            llm_response: LLM 响应内容
            
        Returns:
            解析后的分析结果
        """
        # 简单解析，提取关键信息
        parsed = {
            "company_essence": "",
            "munger_analysis": "",
            "industry_analysis": "",
            "auditor_analysis": "",
            "final_score": "",
            "decision": "",
            "reasons": []
        }
        
        # 提取关键段落（可以根据实际响应优化）
        lines = llm_response.split("\n")
        current_section = ""
        
        for line in lines:
            if "芒格视角" in line:
                current_section = "munger_analysis"
            elif "产业专家视角" in line:
                current_section = "industry_analysis"
            elif "审计专家视角" in line:
                current_section = "auditor_analysis"
            elif "最终得分" in line:
                parsed["final_score"] = line
            elif "芒格的决定" in line:
                parsed["decision"] = line
            elif "核心理由" in line:
                parsed["reasons"].append(line)
            
            # 累积内容
            if current_section and line.strip():
                parsed[current_section] += line + "\n"
        
        return parsed
    
    def _generate_recommendation(self, llm_response: str) -> Dict:
        """
        生成投资建议
        
        Args:
            llm_response: LLM 响应内容
            
        Returns:
            投资建议字典
        """
        recommendation = {
            "rating": "持有",  # 买入/卖出/持有
            "score": 5,
            "target_price": "",
            "time_horizon": "",
            "confidence": "中等",
            "key_points": []
        }
        
        # 从响应中提取评分和决定
        if "买入" in llm_response:
            recommendation["rating"] = "买入"
            recommendation["score"] = 8
        elif "卖出" in llm_response:
            recommendation["rating"] = "卖出"
            recommendation["score"] = 3
        elif "持有" in llm_response:
            recommendation["rating"] = "持有"
            recommendation["score"] = 5
        elif "太难了" in llm_response:
            recommendation["rating"] = "观望"
            recommendation["score"] = 5
        
        return recommendation
    
    def validate_data(self, data: Dict) -> bool:
        """验证数据完整性"""
        required_fields = [
            "营业收入",
            "归母净利润",
            "毛利率",
            "资产负债率"
        ]
        
        for field in required_fields:
            if field not in data:
                return False
        
        return True
