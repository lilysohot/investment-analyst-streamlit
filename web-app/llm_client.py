"""
LLM API 集成模块
支持多种大语言模型 API
"""

import os
import json
from typing import Dict, Optional, List
from datetime import datetime
import requests


class LLMClient:
    """LLM 客户端基类"""
    
    def __init__(self, api_key: str, base_url: str = ""):
        self.api_key = api_key
        self.base_url = base_url
        self.model = ""
    
    def chat(self, messages: List[Dict], **kwargs) -> str:
        """
        发送聊天请求
        
        Args:
            messages: 消息列表
            kwargs: 其他参数
            
        Returns:
            AI 回复内容
        """
        raise NotImplementedError


class ClaudeClient(LLMClient):
    """Claude API 客户端"""
    
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.base_url = "https://api.anthropic.com/v1"
        self.model = "claude-3-sonnet-20240229"
    
    def chat(self, messages: List[Dict], **kwargs) -> str:
        """
        调用 Claude API
        
        Args:
            messages: 消息列表
            kwargs: 其他参数
            
        Returns:
            AI 回复内容
        """
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
        
        # 转换消息格式
        system_message = ""
        chat_messages = []
        
        for msg in messages:
            if msg["role"] == "system":
                system_message = msg["content"]
            else:
                chat_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        payload = {
            "model": self.model,
            "max_tokens": 4096,
            "system": system_message,
            "messages": chat_messages
        }
        
        payload.update(kwargs)
        
        response = requests.post(
            f"{self.base_url}/messages",
            headers=headers,
            json=payload
        )
        
        if response.status_code != 200:
            raise Exception(f"Claude API 错误：{response.text}")
        
        data = response.json()
        return data["content"][0]["text"]


class OpenAIClient(LLMClient):
    """OpenAI API 客户端"""
    
    def __init__(self, api_key: str, base_url: str = ""):
        super().__init__(api_key, base_url or "https://api.openai.com/v1")
        self.model = "gpt-4-turbo-preview"
    
    def chat(self, messages: List[Dict], **kwargs) -> str:
        """
        调用 OpenAI API
        
        Args:
            messages: 消息列表
            kwargs: 其他参数
            
        Returns:
            AI 回复内容
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": 4096
        }
        
        payload.update(kwargs)
        
        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload
        )
        
        if response.status_code != 200:
            raise Exception(f"OpenAI API 错误：{response.text}")
        
        data = response.json()
        return data["choices"][0]["message"]["content"]


class LocalLLMClient(LLMClient):
    """本地 LLM 客户端（如 Ollama）"""
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        super().__init__("", base_url)
        self.model = "qwen2.5:72b"
    
    def chat(self, messages: List[Dict], **kwargs) -> str:
        """
        调用本地 LLM
        
        Args:
            messages: 消息列表
            kwargs: 其他参数
            
        Returns:
            AI 回复内容
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        response = requests.post(
            f"{self.base_url}/api/chat",
            json=payload
        )
        
        if response.status_code != 200:
            raise Exception(f"本地 LLM 错误：{response.text}")
        
        data = response.json()
        return data["message"]["content"]

class DashScopeClient(LLMClient):
    """DashScope API 客户端"""
    
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
        self.model = "qwen3.5-plus"
    
    def chat(self, messages: List[Dict], **kwargs) -> str:
        """
        调用 DashScope API
        
        Args:
            messages: 消息列表
            kwargs: 其他参数
            
        Returns:
            AI 回复内容
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # 转换消息格式
        chat_messages = []
        
        for msg in messages:
            chat_messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        # DashScope 兼容 OpenAI 格式的 payload
        payload = {
            "model": self.model,
            "messages": chat_messages,  # 顶层 messages 参数
            "max_tokens": 4096
        }
        
        # 可选参数
        if "temperature" in kwargs:
            payload["temperature"] = kwargs.pop("temperature")
        if "top_p" in kwargs:
            payload["top_p"] = kwargs.pop("top_p")
        
        payload.update(kwargs)
        
        # 重试机制
        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=100  # 60 秒超时
                )
                
                if response.status_code != 200:
                    try:
                        error_data = response.json()
                        raise Exception(f"DashScope API 错误 ({response.status_code}): {error_data}")
                    except:
                        raise Exception(f"DashScope API 错误 ({response.status_code}): {response.text}")
                
                data = response.json()
                
                # 兼容多种响应格式
                try:
                    if "choices" in data and len(data["choices"]) > 0:
                        return data["choices"][0]["message"]["content"]
                    elif "output" in data and "choices" in data["output"]:
                        return data["output"]["choices"][0]["message"]["content"]
                    else:
                        return str(data)
                except (KeyError, IndexError) as e:
                    raise Exception(f"DashScope API 响应解析失败：{str(e)}, 原始响应：{data}")
                    
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    print(f"请求超时，正在重试 ({attempt + 1}/{max_retries})...")
                    import time
                    time.sleep(2)  # 等待 2 秒后重试
                else:
                    raise Exception("DashScope API 请求超时，请检查网络连接或稍后重试")
            except requests.exceptions.RequestException as e:
                if attempt < max_retries - 1:
                    print(f"网络错误，正在重试 ({attempt + 1}/{max_retries})...")
                    import time
                    time.sleep(2)
                else:
                    raise Exception(f"DashScope API 网络错误：{str(e)}")
        
        raise Exception("DashScope API 调用失败")

def create_llm_client(provider: str = "claude", api_key: str = "", **kwargs) -> LLMClient:
    """
    创建 LLM 客户端
    
    Args:
        provider: 提供商 (claude/openai/local/dashscope)
        api_key: API 密钥
        kwargs: 其他参数
        
    Returns:
        LLM 客户端实例
    """
    providers = {
        "claude": ClaudeClient,
        "openai": OpenAIClient,
        "local": LocalLLMClient,
        "dashscope": DashScopeClient,
    }
    
    if provider not in providers:
        raise ValueError(f"不支持的提供商：{provider}")
    
    return providers[provider](api_key, **kwargs)
