#!/usr/bin/env python3
"""
在单个终端中启动前端和后端的脚本
"""
import sys
import os
import subprocess
import threading
import time
import requests
import signal

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class AIToolsHubLauncher:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        
    def start_backend(self):
        """启动后端服务"""
        print("🚀 启动后端服务...")
        try:
            # 使用 uvicorn 启动后端
            self.backend_process = subprocess.Popen([
                "uvicorn", "src.api.main:app",
                "--host", "0.0.0.0",
                "--port", "8000",
                "--reload"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # 等待后端启动
            for i in range(30):  # 等待最多30秒
                try:
                    response = requests.get("http://localhost:8000/", timeout=2)
                    if response.status_code == 200:
                        print("✅ 后端服务启动成功！")
                        return True
                except:
                    pass
                time.sleep(1)
                print(f"⏳ 等待后端启动... ({i+1}/30)")
            
            print("❌ 后端启动超时")
            return False
            
        except Exception as e:
            print(f"❌ 后端启动失败: {e}")
            return False
    
    def start_frontend(self):
        """启动前端服务"""
        print("🌐 启动前端服务...")
        try:
            self.frontend_process = subprocess.Popen([
                "streamlit", "run", "src/ui/app.py",
                "--server.port", "8501",
                "--server.address", "0.0.0.0",
                "--browser.gatherUsageStats", "false"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # 等待前端启动
            for i in range(20):  # 等待最多20秒
                try:
                    response = requests.get("http://localhost:8501/", timeout=2)
                    if response.status_code == 200:
                        print("✅ 前端服务启动成功！")
                        return True
                except:
                    pass
                time.sleep(1)
                print(f"⏳ 等待前端启动... ({i+1}/20)")
            
            print("✅ 前端服务已启动（可能需要几秒钟完全加载）")
            return True
            
        except Exception as e:
            print(f"❌ 前端启动失败: {e}")
            return False
    
    def check_services(self):
        """检查服务状态"""
        print("\n🔍 检查服务状态...")
        
        # 检查后端
        try:
            response = requests.get("http://localhost:8000/", timeout=5)
            if response.status_code == 200:
                print("✅ 后端服务运行正常")
                
                # 检查模型状态
                models_response = requests.get("http://localhost:8000/api/models", timeout=5)
                if models_response.status_code == 200:
                    models = models_response.json()
                    print(f"📊 已注册 {len(models)} 个AI模型:")
                    for model in models:
                        status = "✅" if model['available'] else "❌"
                        print(f"   {status} {model['name']} ({model['type']})")
                else:
                    print("⚠️ 无法获取模型信息")
            else:
                print("❌ 后端服务异常")
        except Exception as e:
            print(f"❌ 后端服务连接失败: {e}")
        
        # 检查前端
        try:
            response = requests.get("http://localhost:8501/", timeout=5)
            if response.status_code == 200:
                print("✅ 前端服务运行正常")
            else:
                print("❌ 前端服务异常")
        except Exception as e:
            print(f"⚠️ 前端服务可能仍在加载: {e}")
    
    def stop_services(self):
        """停止所有服务"""
        print("\n🛑 正在停止服务...")
        
        if self.backend_process:
            self.backend_process.terminate()
            print("⏹️ 后端服务已停止")
            
        if self.frontend_process:
            self.frontend_process.terminate()
            print("⏹️ 前端服务已停止")
    
    def run(self):
        """运行应用"""
        print("🚀 AI Tools Hub 启动器")
        print("=" * 50)
        
        # 启动后端
        if not self.start_backend():
            print("❌ 后端启动失败，退出")
            return
        
        time.sleep(2)
        
        # 启动前端
        if not self.start_frontend():
            print("❌ 前端启动失败，但后端仍在运行")
        
        time.sleep(3)
        
        # 检查服务状态
        self.check_services()
        
        print("\n" + "=" * 50)
        print("🎉 AI Tools Hub 已启动！")
        print("📍 前端地址: http://localhost:8501")
        print("📍 后端API: http://localhost:8000/docs")
        print("💡 按 Ctrl+C 停止服务")
        print("=" * 50)
        
        try:
            # 保持运行
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_services()
            print("\n👋 服务已停止，再见！")

def signal_handler(sig, frame):
    """处理信号"""
    print("\n\n🛑 收到停止信号...")
    sys.exit(0)

if __name__ == "__main__":
    # 注册信号处理器
    signal.signal(signal.SIGINT, signal_handler)
    
    launcher = AIToolsHubLauncher()
    launcher.run()
