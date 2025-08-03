import os
from typing import Dict, Optional
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from pydantic import BaseModel

load_dotenv()

class ModelConfig(BaseSettings):
    name: str
    api_key: str
    secret_key: Optional[str] = None  # 有些模型可能不需要 secret_key
    base_url: Optional[str] = None

class Settings(BaseSettings):
    # 模型配置
    models: Dict[str, ModelConfig] = {
        "OpenAI": ModelConfig(name="OpenAI", api_key=os.getenv("OPENAI_API_KEY", ""), base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")),
        "DeepSeek": ModelConfig(name="DeepSeek", api_key=os.getenv("DEEPSEEK_API_KEY", ""), base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")),
        "WenyanYixin": ModelConfig(name="WenyanYixin", api_key=os.getenv("WENXIN_API_KEY", ""), secret_key=os.getenv("WENXIN_SECRET_KEY", "")),
        "Claude": ModelConfig(name="Claude", api_key=os.getenv("CLAUDE_API_KEY", "")),
        "Qianwen": ModelConfig(name="Qianwen", api_key=os.getenv("QIANWEN_API_KEY", "")),
        "Zhipu": ModelConfig(name="Zhipu", api_key=os.getenv("ZHIPU_API_KEY", ""), base_url=os.getenv("ZHIPU_BASE_URL", "")),
        "Xinghuo": ModelConfig(name="Xinghuo", api_key=os.getenv("XINGHUO_API_KEY", ""), secret_key=os.getenv("XINGHUO_SECRET_KEY", ""))
    }
    
    # 应用配置
    app_host: str = os.getenv("APP_HOST", "0.0.0.0")
    app_port: int = int(os.getenv("APP_PORT", "8000"))
    debug: bool = os.getenv("DEBUG", "True").lower() == "true"
    
    # Redis配置
    redis_host: str = os.getenv("REDIS_HOST", "localhost")
    redis_port: int = int(os.getenv("REDIS_PORT", "6379"))
    redis_db: int = int(os.getenv("REDIS_DB", "0"))

settings = Settings()
