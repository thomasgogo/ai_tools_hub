#!/usr/bin/env python3
"""
启动后端API服务
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    import uvicorn
    from src.api.main import app
    
    print("🚀 启动AI Tools Hub后端服务...")
    print("📍 API文档地址: http://localhost:8000/docs")
    print("🔗 健康检查: http://localhost:8000/")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True
    )
