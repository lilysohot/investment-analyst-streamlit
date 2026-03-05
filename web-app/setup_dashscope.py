"""
配置 DashScope API 密钥
"""

import json
import os


def setup_dashscope():
    """配置 DashScope API"""
    print("=" * 50)
    print("配置 DashScope（通义千问）API")
    print("=" * 50)
    print()
    
    # 获取 API 密钥
    print("请输入您的 DashScope API 密钥：")
    print("获取方式：https://dashscope.console.aliyun.com/apiKey")
    print()
    
    api_key = input("API 密钥 (sk-开头): ").strip()
    
    if not api_key:
        print("❌ 错误：API 密钥不能为空！")
        return False
    
    if not api_key.startswith("sk-"):
        print("⚠️  警告：API 密钥通常以 sk- 开头")
        confirm = input("是否继续使用？(y/n): ").strip().lower()
        if confirm != 'y':
            return False
    
    # 创建配置文件
    config = {
        "llm": {
            "provider": "dashscope",
            "api_key": api_key,
            "base_url": ""
        },
        "analysis": {
            "default_depth": "standard",
            "include_charts": True,
            "max_retries": 3
        },
        "output": {
            "format": ["md", "html"],
            "output_dir": "outputs"
        }
    }
    
    # 保存配置
    config_file = "config.json"
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    
    print()
    print("=" * 50)
    print(f"✅ 配置已保存到 {config_file}")
    print("=" * 50)
    print()
    
    # 测试连接
    print("是否立即测试 API 连接？")
    test = input("输入 y 测试，其他键跳过：").strip().lower()
    
    if test == 'y':
        print()
        print("正在测试连接...")
        try:
            from llm_client import create_llm_client
            
            client = create_llm_client("dashscope", api_key)
            response = client.chat([
                {"role": "user", "content": "你好，请用一句话介绍你自己。"}
            ])
            
            print()
            print("=" * 50)
            print("✅ API 连接成功！")
            print("=" * 50)
            print()
            print(f"AI 回复：{response[:100]}...")
            print()
            print("现在可以运行：start.bat 启动应用")
            
        except Exception as e:
            print()
            print("=" * 50)
            print(f"❌ API 连接失败：{str(e)}")
            print("=" * 50)
            print()
            print("请检查：")
            print("1. API 密钥是否正确")
            print("2. 网络连接是否正常")
            print("3. 账号是否有余额")
    else:
        print()
        print("配置完成！")
        print("运行 start.bat 启动应用")
    
    return True


if __name__ == "__main__":
    try:
        setup_dashscope()
    except KeyboardInterrupt:
        print("\n\n配置已取消")
    except Exception as e:
        print(f"\n❌ 配置失败：{str(e)}")
        import traceback
        traceback.print_exc()
