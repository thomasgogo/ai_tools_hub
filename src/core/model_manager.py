from typing import Dict, List, Any, Optional
from .base_model import BaseAIModel
import asyncio

class ModelManager:
    """AI模型管理器"""
    
    def __init__(self):
        self.models: Dict[str, BaseAIModel] = {}
        
    def register_model(self, model: BaseAIModel):
        """注册模型"""
        self.models[model.name] = model
        
    async def initialize_all(self):
        """初始化所有模型"""
        tasks = [model.initialize() for model in self.models.values()]
        await asyncio.gather(*tasks, return_exceptions=True)
        
    def get_available_models(self) -> List[str]:
        """获取可用模型列表"""
        return [name for name, model in self.models.items() if model.is_available]
        
    def get_model(self, name: str) -> Optional[BaseAIModel]:
        """根据名称获取模型"""
        return self.models.get(name)
        
    def get_all_models_info(self) -> List[Dict[str, Any]]:
        """获取所有模型信息"""
        return [model.get_model_info() for model in self.models.values()]

# 全局模型管理器实例
model_manager = ModelManager()
