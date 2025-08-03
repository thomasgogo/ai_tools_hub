#!/usr/bin/env python3
"""
启动前端Streamlit界面
"""
import sys
import os
import subprocess

if __name__ == "__main__":
    print("🌐 启动AI Tools Hub前端界面...")
    print("📍 访问地址: http://localhost:8501")
    print("⚠️  请确保后端服务已启动 (http://localhost:8000)")
    
    # 启动Streamlit应用
    subprocess.run([
        "streamlit", "run", "src/ui/app.py",
        "--server.port", "8501",
        "--server.address", "0.0.0.0",
        "--browser.gatherUsageStats", "false"
    ])
