#!/usr/bin/env python3
"""
AI Tools Hub 启动脚本
"""
import sys
import os
import subprocess
import threading
import time

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def start_backend():
    """启动FastAPI后端"""
    print("启动后端服务...")
    os.system("uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload")

def start_frontend():
    """启动Streamlit前端"""
    print("等待后端启动...")
    time.sleep(3)  # 等待后端启动
    print("启动前端界面...")
    os.system("streamlit run src/ui/app.py --server.port 8501")

if __name__ == "__main__":
    # 创建线程
    backend_thread = threading.Thread(target=start_backend)
    frontend_thread = threading.Thread(target=start_frontend)
    
    # 启动后端
    backend_thread.daemon = True
    backend_thread.start()
    
    # 启动前端
    frontend_thread.daemon = True
    frontend_thread.start()
    
    try:
        # 保持主线程运行
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n正在关闭应用...")
        sys.exit(0)
