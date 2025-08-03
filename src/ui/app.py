import streamlit as st
import requests
import json
from datetime import datetime

# 页面配置
st.set_page_config(
    page_title="AI Tools Hub",
    page_icon="🤖",
    layout="wide"
)

st.title('🤖 AI Tools Hub')
st.markdown('---')

# 后端连接配置
backend_url = "http://localhost:8000"

# 侧边栏
st.sidebar.title('⚙️ 设置')

# 检查后端连接
try:
    health_response = requests.get(f"{backend_url}/", timeout=5)
    if health_response.status_code == 200:
        st.sidebar.success('✅ 后端连接正常')
        
        # 获取模型列表
        models_response = requests.get(f"{backend_url}/api/models", timeout=5)
        models = models_response.json() if models_response.status_code == 200 else []
        
        if models:
            st.sidebar.subheader('🤖 可用模型')
            for model in models:
                status_icon = '✅' if model['available'] else '❌'
                st.sidebar.write(f"{status_icon} {model['name']} ({model['type']})")
            
            # 模型选择模式
            chat_mode = st.sidebar.radio(
                "💬 对话模式",
                ["单模型对话", "多模型对话"],
                index=0
            )
            
            available_models = [m['name'] for m in models if m['available']]
            if available_models:
                if chat_mode == "单模型对话":
                    selected_model = st.sidebar.selectbox("🎯 选择模型", available_models)
                    selected_models = [selected_model]
                else:
                    selected_models = st.sidebar.multiselect(
                        "🎯 选择多个模型",
                        available_models,
                        default=available_models[:3] if len(available_models) >= 3 else available_models
                    )
                    selected_model = None
            else:
                selected_model = None
                selected_models = []
                st.sidebar.warning('⚠️ 暂无可用模型')
        else:
            selected_model = None
            selected_models = []
            st.sidebar.error('❌ 未找到模型')
            chat_mode = "单模型对话"  # 默认模式
except requests.exceptions.RequestException as e:
    st.sidebar.error(f'❌ 后端连接失败: {str(e)}')
    selected_model = None
    selected_models = []
    models = []
    chat_mode = "单模型对话"  # 默认模式

# 初始化聊天历史
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# 用户输入（必须在顶级使用，不能在columns内）
user_message = st.chat_input("请输入您的消息...")

# 主界面
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader('💬 聊天界面')
    
    # 显示聊天历史
    chat_container = st.container()
    with chat_container:
        for chat in st.session_state.chat_history:
            with st.chat_message(chat['role']):
                if chat['content'].startswith('**'):
                    st.markdown(chat['content'])
                else:
                    st.write(chat['content'])
                if 'timestamp' in chat:
                    st.caption(chat['timestamp'])
    
    if user_message:
        # 添加用户消息到历史
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_message,
            'timestamp': timestamp
        })
        
        # 显示用户消息
        with st.chat_message('user'):
            st.write(user_message)
            st.caption(timestamp)
        
        if selected_models:
            if chat_mode == "单模型对话":
                # 单模型对话
                try:
                    with st.spinner(f'正在使用 {selected_model} 处理...'):
                        response = requests.post(
                            f"{backend_url}/api/chat/{selected_model}",
                            json={"message": user_message},
                            timeout=30
                        )
                    
                    if response.status_code == 200:
                        ai_reply = response.json().get("response", "未知错误")
                    else:
                        ai_reply = f"请求失败: {response.status_code} - {response.text}"
                        
                except requests.exceptions.RequestException as e:
                    ai_reply = f"网络请求错误: {str(e)}"
                except Exception as e:
                    ai_reply = f"未知错误: {str(e)}"
                
                # 添加AI回复到历史
                ai_timestamp = datetime.now().strftime("%H:%M:%S")
                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': ai_reply,
                    'timestamp': ai_timestamp
                })
                
                # 显示AI回复
                with st.chat_message('assistant'):
                    st.write(ai_reply)
                    st.caption(ai_timestamp)
                    
            else:
                # 多模型对话
                try:
                    with st.spinner(f'正在使用 {len(selected_models)} 个模型同时处理...'):
                        response = requests.post(
                            f"{backend_url}/api/multi-chat",
                            json={"message": user_message, "models": selected_models},
                            timeout=60
                        )
                    
                    if response.status_code == 200:
                        multi_responses = response.json()
                        
                        # 显示每个模型的回复
                        ai_timestamp = datetime.now().strftime("%H:%M:%S")
                        
                        for model_name, result in multi_responses["responses"].items():
                            status_icon = "✅" if result["status"] == "success" else "❌"
                            model_reply = f"**{status_icon} {model_name}:**\n{result['response']}"
                            
                            # 添加到历史
                            st.session_state.chat_history.append({
                                'role': 'assistant',
                                'content': model_reply,
                                'timestamp': ai_timestamp,
                                'model': model_name
                            })
                            
                            # 显示回复
                            with st.chat_message('assistant'):
                                st.markdown(model_reply)
                                st.caption(f"{model_name} - {ai_timestamp}")
                    else:
                        st.error(f"多模型请求失败: {response.status_code}")
                        
                except requests.exceptions.RequestException as e:
                    st.error(f"网络请求错误: {str(e)}")
                except Exception as e:
                    st.error(f"未知错误: {str(e)}")
        else:
            st.error('请选择至少一个AI模型')

with col2:
    st.subheader('📊 系统信息')
    
    if models:
        st.write(f"📊 已注册模型: {len(models)}")
        available_count = len([m for m in models if m['available']])
        st.write(f"✅ 可用模型: {available_count}")
    
    # 清空聊天历史
    if st.button('🗑️ 清空聊天历史'):
        st.session_state.chat_history = []
        st.rerun()
