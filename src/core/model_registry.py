"""
模型注册表 - 用于管理和配置AI模型
"""
from typing import Dict, List, Type, Optional
from dataclasses import dataclass
from .base_model import BaseAIModel

@dataclass
class ModelInfo:
    """模型信息"""
    name: str
    display_name: str
    model_class: Type[BaseAIModel]
    description: str
    enabled: bool = True
    requires_secret_key: bool = False

class ModelRegistry:
    """模型注册表"""
    
    def __init__(self):
        self._models: Dict[str, ModelInfo] = {}
    
    def register(self, model_info: ModelInfo):
        """注册模型"""
        self._models[model_info.name] = model_info
    
    def get_model_info(self, name: str) -> Optional[ModelInfo]:
        """获取模型信息"""
        return self._models.get(name)
    
    def get_all_models(self) -> Dict[str, ModelInfo]:
        """获取所有模型"""
        return self._models.copy()
    
    def get_enabled_models(self) -> Dict[str, ModelInfo]:
        """获取启用的模型"""
        return {name: info for name, info in self._models.items() if info.enabled}
    
    def create_model_instance(self, name: str) -> Optional[BaseAIModel]:
        """创建模型实例"""
        model_info = self.get_model_info(name)
        if model_info and model_info.enabled:
            return model_info.model_class()
        return None

# 全局模型注册表
model_registry = ModelRegistry()

def register_default_models():
    """注册默认模型"""
    from ..plugins.openai_model import OpenAIModel
    from ..plugins.deepseek_model import DeepSeekModel
    from ..plugins.wenyan_model import WenyanModel
    from ..plugins.qianwen_model import QianwenModel

    from ..plugins.zhipu_model import ZhipuModel
    from ..plugins.xinghuo_model import XinghuoModel

    # 注册默认模型
    model_registry.register(ModelInfo(
        name="OpenAI",
        display_name="OpenAI GPT",
        model_class=OpenAIModel,
        description="OpenAI GPT-3.5/GPT-4 模型",
        enabled=True
    ))
    
    model_registry.register(ModelInfo(
        name="Zhipu",
        display_name="智谱AI",
        model_class=ZhipuModel,
        description="智谱AI大模型",
        enabled=True
    ))
    
    model_registry.register(ModelInfo(
        name="Xinghuo",
        display_name="讯飞星火",
        model_class=XinghuoModel,
        description="讯飞星火认知模型",
        enabled=True
    ))
    
    model_registry.register(ModelInfo(
        name="DeepSeek",
        display_name="DeepSeek",
        model_class=DeepSeekModel,
        description="DeepSeek 大语言模型",
        enabled=True
    ))
    
    model_registry.register(ModelInfo(
        name="WenyanYixin",
        display_name="文心一言",
        model_class=WenyanModel,
        description="百度文心一言大模型",
        enabled=True,
        requires_secret_key=True
    ))
    
    model_registry.register(ModelInfo(
        name="Qianwen",
        display_name="通义千问",
        model_class=QianwenModel,
        description="阿里巴巴通义千问大模型",
        enabled=True
    ))
