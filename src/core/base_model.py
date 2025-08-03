from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
import asyncio

class BaseAIModel(ABC):
    """AI模型基类"""
    
    def __init__(self, name: str, model_type: str):
        self.name = name
        self.model_type = model_type
        self.is_available = False
        
    @abstractmethod
    async def initialize(self) -> bool:
        """初始化模型"""
        pass
    
    @abstractmethod
    async def chat(self, message: str, history: Optional[List[Dict]] = None) -> str:
        """聊天接口"""
        pass
    
    @abstractmethod
    async def stream_chat(self, message: str, history: Optional[List[Dict]] = None):
        """流式聊天接口"""
        pass
    
    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
        return {
            "name": self.name,
            "type": self.model_type,
            "available": self.is_available
        }
