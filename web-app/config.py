"""
配置管理模块
管理 API 密钥和其他配置
"""

import os
import json
from pathlib import Path
from typing import Dict, Optional


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """加载配置文件"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # 返回默认配置
        return {
            "llm": {
                "provider": "dashscope",  # claude/openai/local
                "api_key": "sk-04a5b7277fc9491bb4a1c2a036b48f2d",
                "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"
            },
            "analysis": {
                "default_depth": "standard",  # quick/standard/deep
                "include_charts": True,
                "max_retries": 3
            },
            "output": {
                "format": ["md", "html"],
                "output_dir": "outputs"
            }
        }
    
    def save_config(self):
        """保存配置"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def get_llm_config(self) -> Dict:
        """获取 LLM 配置"""
        return self.config.get("llm", {})
    
    def set_llm_config(self, provider: str, api_key: str, base_url: str = ""):
        """设置 LLM 配置"""
        self.config["llm"] = {
            "provider": provider,
            "api_key": api_key,
            "base_url": base_url
        }
        self.save_config()
    
    def get_api_key(self, provider: str = "") -> str:
        """
        获取 API 密钥
        
        Args:
            provider: 提供商名称
            
        Returns:
            API 密钥
        """
        # 优先从环境变量获取
        if provider == "claude":
            return os.getenv("ANTHROPIC_API_KEY", self.config["llm"].get("api_key", ""))
        elif provider == "openai":
            return os.getenv("OPENAI_API_KEY", self.config["llm"].get("api_key", ""))
        
        # 默认返回配置的 API 密钥
        return self.config["llm"].get("api_key", "")
    
    def get_analysis_config(self) -> Dict:
        """获取分析配置"""
        return self.config.get("analysis", {})
    
    def get_output_config(self) -> Dict:
        """获取输出配置"""
        return self.config.get("output", {})


def setup_config() -> ConfigManager:
    """
    设置配置
    
    Returns:
        ConfigManager 实例
    """
    config = ConfigManager()
    
    # 检查是否需要配置 API 密钥
    if not config.get_api_key():
        print("⚠️  未配置 API 密钥")
        print("请设置以下方式之一：")
        print("1. 在 config.json 中配置 api_key")
        print("2. 设置环境变量：ANTHROPIC_API_KEY 或 OPENAI_API_KEY")
        print("3. 在 Streamlit 界面中配置")
    
    return config


# 创建全局配置实例
config_manager = ConfigManager()
