# AI Tools Hub 🤖

一个集成多个AI模型的对话平台，支持单模型和多模型同时对话。

## 功能特性

- 🤖 **多AI模型支持**: 集成 OpenAI、DeepSeek、文言一心、通义千问
- 💬 **两种对话模式**: 
  - 单模型对话：与单个AI进行对话
  - 多模型对话：同时与多个AI对话，比较不同模型的回答
- 🌐 **Web界面**: 基于Streamlit的现代化聊天界面
- ⚡ **并发处理**: 多模型对话支持异步并发，快速获取响应
- 📊 **实时状态**: 显示模型可用状态和系统信息
- 🔄 **聊天历史**: 支持聊天记录查看和清理

## 项目结构

```
AI_Tools_Hub/
├── src/
│   ├── core/           # 核心功能模块
│   │   ├── config.py   # 配置管理
│   │   ├── base_model.py # AI模型基类
│   │   └── model_manager.py # 模型管理器
│   ├── plugins/        # AI模型插件
│   │   ├── openai_model.py
│   │   ├── deepseek_model.py
│   │   ├── wenyan_model.py
│   │   └── qianwen_model.py
│   ├── api/           # FastAPI后端
│   │   └── main.py
│   └── ui/            # Streamlit前端
│       └── app.py
├── start_all.py       # 一键启动脚本
├── test_api.py        # API测试脚本
└── requirements.txt   # 依赖包
```

## 快速开始

### 1. 环境准备

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置API密钥

复制 `.env.template` 为 `.env` 并填写您的API密钥：

```bash
cp .env.template .env
# 编辑 .env 文件，填写各个AI服务的API密钥
```

### 3. 启动应用

```bash
# 一键启动前端和后端
source venv/bin/activate && python start_all.py
```

### 4. 访问应用

- 前端界面: http://localhost:8501
- 后端API文档: http://localhost:8000/docs

## API接口

### 获取模型列表
```
GET /api/models
```

### 单模型对话
```
POST /api/chat/{model_name}
{
  "message": "你好"
}
```

### 多模型对话
```
POST /api/multi-chat
{
  "message": "请介绍人工智能",
  "models": ["DeepSeek", "WenyanYixin", "Qianwen"]
}
```

## 测试

运行API测试：
```bash
source venv/bin/activate && python test_api.py
```

## 支持的AI模型

| 模型 | 状态 | 说明 |
|------|------|------|
| OpenAI | ✅ | 需要配置 OPENAI_API_KEY |
| DeepSeek | ✅ | 需要配置 DEEPSEEK_API_KEY |
| 文言一心 | ✅ | 需要配置 WENXIN_API_KEY |
| 通义千问 | ✅ | 需要配置 QIANWEN_API_KEY |

## 开发说明

- 后端使用 FastAPI 提供REST API
- 前端使用 Streamlit 构建Web界面
- 支持异步并发处理多模型请求
- 模块化设计，易于扩展新的AI模型

## 注意事项

- 确保网络连接正常
- API密钥需要有效且有足够配额
- 多模型对话会消耗更多API调用次数

## 许可证

MIT License
