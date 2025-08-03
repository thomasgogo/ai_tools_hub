#!/usr/bin/env python3
"""
测试API功能的脚本
"""
import requests
import json

def test_backend():
    """测试后端API"""
    base_url = "http://localhost:8000"
    
    print("🧪 测试后端API...")
    
    # 测试健康检查
    try:
        response = requests.get(f"{base_url}/")
        print(f"✅ 健康检查: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ 健康检查失败: {e}")
        return
    
    # 测试获取模型列表
    try:
        response = requests.get(f"{base_url}/api/models")
        models = response.json()
        print(f"✅ 获取模型列表: 找到 {len(models)} 个模型")
        for model in models:
            status = "✅" if model['available'] else "❌"
            print(f"   {status} {model['name']}")
    except Exception as e:
        print(f"❌ 获取模型列表失败: {e}")
        return
    
    # 测试单模型对话
    available_models = [m['name'] for m in models if m['available']]
    if available_models:
        test_model = available_models[0]
        try:
            response = requests.post(
                f"{base_url}/api/chat/{test_model}",
                json={"message": "你好，请介绍一下你自己"}
            )
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 单模型对话测试 ({test_model}): {result['response'][:50]}...")
            else:
                print(f"❌ 单模型对话测试失败: {response.status_code}")
        except Exception as e:
            print(f"❌ 单模型对话测试异常: {e}")
    
    # 测试多模型对话
    if len(available_models) >= 2:
        try:
            response = requests.post(
                f"{base_url}/api/multi-chat",
                json={
                    "message": "请用一句话介绍人工智能",
                    "models": available_models[:3]  # 测试前3个模型
                }
            )
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 多模型对话测试: 收到 {len(result['responses'])} 个响应")
                for model_name, res in result['responses'].items():
                    status = "✅" if res['status'] == 'success' else "❌"
                    print(f"   {status} {model_name}: {res['response'][:30]}...")
            else:
                print(f"❌ 多模型对话测试失败: {response.status_code}")
        except Exception as e:
            print(f"❌ 多模型对话测试异常: {e}")
    
    print("🎉 API测试完成！")

if __name__ == "__main__":
    test_backend()
