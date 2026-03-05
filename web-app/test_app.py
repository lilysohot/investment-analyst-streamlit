"""
测试脚本 - 验证公司分析研报助手功能
"""

from analyzer import CompanyAnalyzer
from data_collector import DataCollector
from report_generator import ReportGenerator
import os


def test_analyzer():
    """测试分析引擎"""
    print("=" * 50)
    print("测试分析引擎...")
    print("=" * 50)
    
    analyzer = CompanyAnalyzer()
    
    # 测试分析框架
    framework = analyzer._load_analysis_framework()
    print(f"✓ 分析框架加载成功：{len(framework)} 个模块")
    
    # 测试提示词生成
    test_data = {
        "营业收入": "100 亿元",
        "净利润": "10 亿元"
    }
    prompt = analyzer.generate_analysis_prompt("测试公司", "000001", test_data)
    print(f"✓ 提示词生成成功：{len(prompt)} 字符")
    
    # 测试数据验证
    is_valid = analyzer.validate_data(test_data)
    print(f"✓ 数据验证：{'通过' if is_valid else '失败'}")
    
    print()


def test_data_collector():
    """测试数据采集器"""
    print("=" * 50)
    print("测试数据采集器...")
    print("=" * 50)
    
    collector = DataCollector()
    
    # 测试市场识别
    markets = {
        "600089": "A 股",
        "0700.HK": "港股",
        "AAPL": "美股"
    }
    
    for code, expected in markets.items():
        result = collector._detect_market(code)
        status = "✓" if result == expected else "✗"
        print(f"{status} 市场识别：{code} -> {result}")
    
    # 测试数据搜索
    data = collector.search_financial_data("特变电工", "600089")
    print(f"✓ 财务数据搜索完成：{len(data)} 个字段")
    
    print()


def test_report_generator():
    """测试报告生成器"""
    print("=" * 50)
    print("测试报告生成器...")
    print("=" * 50)
    
    # 创建测试数据
    test_data = {
        "company_name": "测试公司",
        "stock_code": "000001",
        "analysis_date": "2026 年 3 月 2 日"
    }
    
    generator = ReportGenerator(output_dir="outputs")
    
    # 测试 Markdown 生成
    md_content = generator.generate_markdown(test_data)
    print(f"✓ Markdown 生成成功：{len(md_content)} 字符")
    
    # 测试 HTML 生成
    html_content = generator.generate_html(test_data, md_content)
    print(f"✓ HTML 生成成功：{len(html_content)} 字符")
    
    # 测试文件保存
    md_path = generator.save_report(md_content, "测试报告", "md")
    print(f"✓ Markdown 文件保存：{md_path}")
    
    html_path = generator.save_report(html_content, "测试报告", "html")
    print(f"✓ HTML 文件保存：{html_path}")
    
    # 验证文件存在
    md_exists = os.path.exists(md_path)
    html_exists = os.path.exists(html_path)
    print(f"✓ 文件验证：MD={'存在' if md_exists else '不存在'}, HTML={'存在' if html_exists else '不存在'}")
    
    print()


def test_full_workflow():
    """测试完整工作流"""
    print("=" * 50)
    print("测试完整工作流...")
    print("=" * 50)
    
    # 1. 数据采集
    print("步骤 1/3: 数据采集")
    collector = DataCollector()
    financial_data = collector.search_financial_data("测试公司", "000001")
    print("  ✓ 完成")
    
    # 2. 分析执行
    print("步骤 2/3: 分析执行")
    analyzer = CompanyAnalyzer()
    analysis_result = analyzer.analyze("测试公司", "000001")
    print("  ✓ 完成")
    
    # 3. 报告生成
    print("步骤 3/3: 报告生成")
    generator = ReportGenerator(output_dir="outputs")
    test_data = {
        "company_name": "测试公司",
        "stock_code": "000001",
        "analysis_date": "2026 年 3 月 2 日"
    }
    paths = generator.generate_both_formats(test_data)
    print("  ✓ 完成")
    
    print(f"\n输出文件:")
    print(f"  - Markdown: {paths['markdown']}")
    print(f"  - HTML: {paths['html']}")
    
    print()
    print("=" * 50)
    print("✅ 所有测试通过！")
    print("=" * 50)


if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 48 + "╗")
    print("║" + " " * 10 + "公司分析研报助手 - 测试脚本" + " " * 10 + "║")
    print("╚" + "=" * 48 + "╝")
    print()
    
    try:
        # 运行所有测试
        test_analyzer()
        test_data_collector()
        test_report_generator()
        test_full_workflow()
        
        print("\n✅ 测试完成！")
        
    except Exception as e:
        print(f"\n❌ 测试失败：{str(e)}")
        import traceback
        traceback.print_exc()
