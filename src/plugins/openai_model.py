from openai import OpenAI
from ..core.base_model import BaseAIModel
from ..core.config import settings
from typing import Dict, List, Any, Optional
import asyncio

class OpenAIModel(BaseAIModel):
    """OpenAI 模型实现"""
    
    def __init__(self):
        super().__init__(name="OpenAI", model_type="chatbot")
        config = settings.models[self.name]
        self.api_key = config.api_key
        self.base_url = config.base_url
        self.client = None
        
    async def initialize(self) -> bool:
        """初始化 OpenAI 模型"""
        if self.api_key and self.api_key != "demo_key_placeholder":
            try:
                self.client = OpenAI(api_key=self.api_key)
                self.is_available = True
            except Exception as e:
                print(f"OpenAI初始化失败: {e}")
                self.is_available = False
        else:
            print("OpenAI API密钥未配置")
            self.is_available = False
        return self.is_available
    
    async def chat(self, message: str, history: Optional[List[Dict]] = None) -> str:
        """发送消息到 OpenAI GPT 并获取响应"""
        if not self.is_available or not self.client:
            return "OpenAI 模型不可用，请配置有效的API密钥"
        
        try:
            messages = [{"role": "system", "content": "你是一个有用的AI助手。"}]
            if history:
                messages.extend(history)
            messages.append({"role": "user", "content": message})
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI API错误: {str(e)}"

    async def stream_chat(self, message: str, history: Optional[List[Dict]] = None):
        """流式获取聊天响应"""
        yield "流式聊天功能暂未实现"
