"""
调试环境测试脚本
用于验证打印调试是否正常工作
"""

def test_print_debugging():
    """测试打印调试"""
    print("=" * 80)
    print("🧪 开始测试打印调试功能")
    print("=" * 80)
    
    print("步骤 1: 检查 Python 版本")
    import sys
    print(f"  Python 版本：{sys.version}")
    
    print("\n步骤 2: 检查 Streamlit 是否可用")
    try:
        import streamlit
        print(f"  ✅ Streamlit 版本：{streamlit.__version__}")
    except ImportError:
        print("  ❌ Streamlit 未安装")
    
    print("\n步骤 3: 检查 analyzer 模块")
    try:
        from analyzer import CompanyAnalyzer
        print("  ✅ analyzer 模块导入成功")
        
        # 测试打印语句
        print("\n步骤 4: 测试打印调试输出")
        print("-" * 80)
        print("以下是 analyzer.py 中应该看到的输出格式：")
        print("=" * 80)
        print("🔍 开始分析：测试公司 (000001)")
        print("=" * 80)
        print("⚙️  初始化 LLM 客户端...")
        print("📋 使用提供商：dashscope")
        print("📝 提示词生成完成，长度：2847 字符")
        print("📞 正在调用 LLM API...")
        print("✅ LLM 响应成功！响应长度：5234 字符")
        print("📄 响应预览：# 测试公司深度分析报告...")
        print("🔍 正在解析 LLM 响应...")
        print("    → 进入 _parse_llm_response 方法")
        print("    → llm_response 长度：5234 字符")
        print("    → 已创建 parsed 字典，包含 7 个字段")
        print("    → 开始解析 156 行文本...")
        print("✅ 解析完成，提取了 7 个分析字段")
        print("-" * 80)
        
    except Exception as e:
        print(f"  ❌ analyzer 模块导入失败：{e}")
    
    print("\n步骤 5: 检查调试器状态")
    import sys
    if sys.gettrace() is not None:
        print("  ✅ 调试器已激活")
    else:
        print("  ℹ️  调试器未激活（这不影响打印调试）")
    
    print("\n" + "=" * 80)
    print("✅ 测试完成！")
    print("=" * 80)
    print("\n如果能看到上述所有输出，说明打印调试功能正常工作。")
    print("在 Streamlit 中运行时，请查看终端窗口获取这些输出。")

if __name__ == "__main__":
    test_print_debugging()
