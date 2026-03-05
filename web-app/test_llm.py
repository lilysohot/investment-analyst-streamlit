"""
测试 LLM API 配置
"""

from llm_client import create_llm_client
from config import ConfigManager
import sys


def test_llm_connection():
    """测试 LLM 连接"""
    print("=" * 50)
    print("测试 LLM API 连接")
    print("=" * 50)
    print()
    
    # 加载配置
    config = ConfigManager()
    llm_config = config.get_llm_config()
    
    provider = llm_config.get("provider", "claude")
    api_key = llm_config.get("api_key", "")
    
    print(f"当前配置：")
    print(f"  提供商：{provider}")
    print(f"  API 密钥：{'已配置' if api_key else '❌ 未配置'}")
    print()
    
    if not api_key:
        print("❌ 错误：未配置 API 密钥")
        print()
        print("请按以下步骤配置：")
        print("1. 复制 config.example.json 为 config.json")
        print("2. 在 config.json 中填写 API 密钥")
        print("3. 或设置环境变量：ANTHROPIC_API_KEY / OPENAI_API_KEY")
        print()
        print("详细说明请查看：API 配置指南.md")
        return False
    
    # 创建客户端
    try:
        print(f"正在连接 {provider} API...")
        client = create_llm_client(provider, api_key)
        
        # 发送测试消息
        print("发送测试消息...")
        response = client.chat([
            {"role": "user", "content": "你好，请用一句话介绍你自己。"}
        ])
        
        print(f"✅ API 连接成功！")
        print()
        print(f"AI 回复：{response[:100]}...")
        print()
        print("=" * 50)
        print("✅ API 配置正确，可以开始使用！")
        print("=" * 50)
        
        return True
        
    except Exception as e:
        print(f"❌ API 连接失败：{str(e)}")
        print()
        print("请检查：")
        print("1. API 密钥是否正确")
        print("2. 网络连接是否正常")
        print("3. 账号是否有余额")
        print()
        return False


if __name__ == "__main__":
    success = test_llm_connection()
    sys.exit(0 if success else 1)
