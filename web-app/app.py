"""
公司分析研报助手 - Streamlit 主应用
"""

import streamlit as st
from analyzer import CompanyAnalyzer
from data_collector import DataCollector, collect_company_data
from report_generator import ReportGenerator
from config import ConfigManager
import os
import time
from datetime import datetime


# 页面配置
st.set_page_config(
    page_title="公司分析研报助手",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义 CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2c3e50;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #7f8c8d;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #3498db;
        color: white;
        font-size: 1.1rem;
        padding: 0.5rem 1rem;
    }
    .progress-box {
        background-color: #ecf0f1;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """主函数"""
    
    # 标题
    st.markdown('<h1 class="main-header">📊 公司分析研报助手</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">基于三维合一投资决策委员会框架</p>', unsafe_allow_html=True)
    
    # 侧边栏
    with st.sidebar:
        st.header("⚙️ 配置选项")
        
        analysis_depth = st.selectbox(
            "分析深度",
            ["标准分析", "深度分析", "快速分析"],
            help="选择分析详细程度"
        )
        
        include_charts = st.checkbox(
            "包含图表",
            value=True,
            help="是否在 HTML 报告中包含可视化图表"
        )
        
        st.divider()
        
        # API 配置
        st.subheader("🔑 API 配置")
        
        config = ConfigManager()
        llm_config = config.get_llm_config()
        
        # 确保 provider 在列表中
        provider = llm_config.get("provider", "dashscope")
        provider_list = ["dashscope", "claude", "openai", "local"]
        if provider not in provider_list:
            provider = "dashscope"
        
        api_provider = st.selectbox(
            "LLM 提供商",
            provider_list,
            index=provider_list.index(provider),
            help="选择使用的 LLM 提供商"
        )
        
        api_key = st.text_input(
            "API 密钥",
            type="password",
            value=llm_config.get("api_key", ""),
            help="输入您的 API 密钥"
        )
        
        if st.button("保存 API 配置"):
            config.set_llm_config(api_provider, api_key)
            st.success("✅ API 配置已保存！")
            st.rerun()
        
        # 显示配置状态
        if api_key:
            st.success("✅ API 已配置")
        else:
            st.warning("⚠️ 未配置 API，分析功能将不可用")
            if st.button("查看配置指南"):
                st.info("请查看 `API 配置指南.md` 了解如何获取和配置 API 密钥")
        
        st.divider()
        
        st.info("""
        ### 三维合一框架
        
        **芒格视角**：护城河、管理层、估值
        
        **产业专家视角**：物理瓶颈、供需、成本曲线
        
        **审计专家视角**：关联交易、现金流、资产质量
        """)
    
    # 主输入区域
    col1, col2 = st.columns([3, 1])
    
    with col1:
        company_input = st.text_input(
            "公司名称或股票代码",
            placeholder="例如：特变电工、600089、AAPL",
            help="输入 A 股、港股或美股的公司名称或代码"
        )
    
    with col2:
        analyze_button = st.button("🚀 开始分析", type="primary")
    
    # 分析逻辑
    if analyze_button and company_input:
        # 初始化分析器
        config = ConfigManager()
        analyzer = CompanyAnalyzer()
        data_collector = DataCollector()
        report_generator = ReportGenerator(output_dir="outputs")
        
        # 解析输入
        company_name, stock_code = parse_input(company_input)
        
        # 检查 API 配置
        api_key = config.get_api_key()
        if not api_key:
            st.error("❌ 请先在侧边栏配置 API 密钥！")
            st.info("查看 `API 配置指南.md` 了解如何获取 API 密钥")
            st.stop()
        
        # 显示进度
        progress_bar = st.progress(0)
        status_text = st.empty()
        progress_details = st.empty()
        
        try:
            # 步骤 1: 数据采集
            status_text.text("📥 正在采集财务数据...")
            progress_details.text("正在搜索公司信息和财务数据...")
            financial_data = collect_company_data(company_name, stock_code)
            progress_bar.progress(15)
            
            # 步骤 2: 执行 LLM 分析
            status_text.text("🔍 正在执行三维合一分析...")
            
            # 定义进度回调
            def progress_callback(progress, message):
                progress_bar.progress(progress)
                progress_details.text(message)
            
            analysis_result = analyzer.analyze(
                company_name, 
                stock_code, 
                financial_data,
                progress_callback
            )
            progress_bar.progress(85)
            
            # 步骤 3: 生成报告
            status_text.text("📝 正在生成分析报告...")
            progress_details.text("正在格式化报告内容...")
            
            # 使用 LLM 生成的 Markdown 内容
            if analysis_result.get("raw_markdown"):
                # 直接使用 LLM 生成的内容
                md_content = analysis_result["raw_markdown"]
            else:
                # 否则使用模板生成
                md_content = report_generator.generate_markdown(analysis_result)
            
            # 保存 Markdown
            md_path = report_generator.save_report(
                md_content,
                f"{company_name}_分析报告",
                "md"
            )
            
            # 生成 HTML
            html_content = report_generator.generate_html(analysis_result, md_content)
            html_path = report_generator.save_report(
                html_content,
                f"{company_name}_分析报告",
                "html"
            )
            
            progress_bar.progress(95)
            time.sleep(0.3)
            
            # 完成
            progress_bar.progress(100)
            status_text.text("✅ 分析完成！")
            progress_details.empty()
            
            # 显示结果
            st.success(f"《{company_name}分析报告》已生成！")
            
            # 下载报告
            st.subheader("📥 下载报告")
            col1, col2 = st.columns(2)
            
            with col1:
                with open(md_path, "r", encoding="utf-8") as f:
                    st.download_button(
                        label="📄 下载 Markdown",
                        data=f.read(),
                        file_name=f"{company_name}_分析报告.md",
                        mime="text/markdown"
                    )
            
            with col2:
                with open(html_path, "r", encoding="utf-8") as f:
                    st.download_button(
                        label="🌐 下载 HTML",
                        data=f.read(),
                        file_name=f"{company_name}_分析报告.html",
                        mime="text/html"
                    )
            
            # 预览报告
            st.subheader("📖 报告预览")
            with open(md_path, "r", encoding="utf-8") as f:
                st.markdown(f.read())
            
        except Exception as e:
            st.error(f"分析过程中出现错误：{str(e)}")
            progress_bar.empty()
    
    elif analyze_button and not company_input:
        st.warning("请输入公司名称或股票代码")
    
    # 使用说明
    with st.expander("📖 使用说明"):
        st.markdown("""
        ### 如何使用
        
        1. **输入公司**：在输入框中输入公司名称或股票代码
        2. **开始分析**：点击"开始分析"按钮
        3. **等待完成**：分析过程约需 2-3 分钟
        4. **下载报告**：下载 Markdown 或 HTML 格式报告
        
        ### 支持的市场
        
        - **A 股**：上海证券交易所、深圳证券交易所
        - **港股**：香港联合交易所
        - **美股**：纽约证券交易所、纳斯达克
        
        ### 分析框架
        
        本报告采用"三维合一投资决策委员会框架"：
        
        - **芒格视角**：评估商业模式、护城河、管理层诚信
        - **产业专家视角**：分析行业趋势、竞争格局、成本优势
        - **审计专家视角**：排查财务风险、关联交易、现金流质量
        
        ### 数据来源
        
        - 公司官方财报
        - 证券交易所公告
        - 财经媒体公开报道
        - 行业研究报告
        """)
    
    # 页脚
    st.divider()
    st.markdown(
        """
        <div style='text-align: center; color: #7f8c8d; font-size: 0.9rem;'>
            公司分析研报助手 v1.0 | 基于三维合一投资决策委员会框架
        </div>
        """,
        unsafe_allow_html=True
    )


def parse_input(user_input: str) -> tuple:
    """
    解析用户输入
    
    Args:
        user_input: 用户输入的公司名称或代码
        
    Returns:
        (company_name, stock_code) 元组
    """
    # 简单解析逻辑，可以优化
    if user_input.isdigit():
        # 纯数字，认为是股票代码
        return "", user_input
    elif any(c.isdigit() for c in user_input):
        # 包含数字，可能是"名称 + 代码"
        parts = user_input.split()
        if len(parts) >= 2:
            return parts[0], parts[1]
        return user_input, ""
    else:
        # 纯文字，认为是公司名称
        return user_input, ""


if __name__ == "__main__":
    main()
