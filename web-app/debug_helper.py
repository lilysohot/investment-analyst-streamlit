"""
调试辅助脚本 - 在关键位置添加打印语句
"""

# 在 analyzer.py 的 analyze 方法开头添加
print("=" * 80)
print("🔍 调试信息 - analyze 方法被调用")
print("=" * 80)
print(f"公司名称：{company_name}")
print(f"股票代码：{stock_code}")
print(f"财务数据：{financial_data is not None}")
print()

# 在 LLM 调用前添加
print("📞 正在调用 LLM API...")
print(f"提示词长度：{len(prompt)}")

# 在 LLM 调用后添加
print("✅ LLM 响应成功！")
print(f"响应长度：{len(llm_response)}")
print(f"响应预览：{llm_response[:200]}...")

# 在解析前添加
print("🔍 正在解析 LLM 响应...")
print(f"调用 _parse_llm_response")

# 在 _parse_llm_response 方法开头添加
print("    → 进入 _parse_llm_response")
print(f"    → llm_response 长度：{len(llm_response)}")

# 在解析后添加
print(f"    → 解析完成，返回：{len(parsed)} 个字段")

# 在返回前添加
print("✅ analyze 方法完成")
print("=" * 80)
