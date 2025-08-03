from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
from src.core.config import settings
from src.core.model_manager import model_manager
from src.core.model_registry import model_registry, register_default_models
import asyncio

app = FastAPI(title="AI Tools Hub")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class MultiChatRequest(BaseModel):
    message: str
    models: List[str]  # 指定要使用的模型列表

@app.on_event("startup")
async def startup_event():
    print("🚀 启动AI Tools Hub后端...")
    
    # 注册默认模型
    register_default_models()
    
    # 从注册表创建模型实例
    enabled_models = model_registry.get_enabled_models()
    for model_name, model_info in enabled_models.items():
        model_instance = model_registry.create_model_instance(model_name)
        if model_instance:
            model_manager.register_model(model_instance)
    
    await model_manager.initialize_all()
    print(f"✅ 已注册 {len(model_manager.models)} 个模型")
    
    # 显示可用模型状态
    for model_name, model in model_manager.models.items():
        status = "✅" if model.is_available else "❌"
        print(f"   {status} {model_name}")

@app.get("/")
async def root():
    return {"message": "AI Tools Hub API", "status": "running"}

@app.get("/api/models")
async def get_models():
    return model_manager.get_all_models_info()

@app.post("/api/chat/{model_name}")
async def chat_with_model(model_name: str, request: ChatRequest):
    model = model_manager.get_model(model_name)
    if not model:
        raise HTTPException(status_code=404, detail=f"Model '{model_name}' not found")
    if not model.is_available:
        raise HTTPException(status_code=503, detail=f"Model '{model_name}' is not available")
    
    try:
        response = await model.chat(request.message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/multi-chat")
async def multi_chat(request: MultiChatRequest):
    """同时与多个AI模型对话"""
    results = {}
    
    # 如果未指定模型，使用所有可用模型
    if not request.models:
        request.models = model_manager.get_available_models()
    
    # 异步并发请求所有模型
    async def get_model_response(model_name: str):
        model = model_manager.get_model(model_name)
        if model and model.is_available:
            try:
                response = await model.chat(request.message)
                return model_name, {"response": response, "status": "success"}
            except Exception as e:
                return model_name, {"response": str(e), "status": "error"}
        else:
            return model_name, {"response": "模型不可用", "status": "unavailable"}
    
    # 并发执行所有模型的对话
    tasks = [get_model_response(model_name) for model_name in request.models]
    responses = await asyncio.gather(*tasks)
    
    # 整理结果
    for model_name, result in responses:
        results[model_name] = result
    
    return {
        "message": request.message,
        "responses": results,
        "total_models": len(request.models)
    }

