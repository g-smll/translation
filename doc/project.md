# AI文档翻译项目

## 项目概述

这是一个基于AI的智能文档翻译系统，采用前后端分离架构，支持PDF、Word、PowerPoint文件的上传、翻译和下载。项目目标是提供高质量的文档翻译服务，保持原文格式的同时实现准确的语言转换。

## Python版本要求

**推荐使用 Python 3.10**

基于依赖包兼容性分析，项目推荐使用Python 3.10版本，具体原因如下：

### 依赖包兼容性分析

| 依赖包 | Python 3.10支持 | 版本要求 | 备注 |
|--------|-----------------|----------|------|
| FastAPI | ✅ 完全支持 | >=0.104.1 | 高性能Web框架，完全兼容Python 3.10 |
| Pydantic | ✅ 完全支持 | >=2.0.0 | 数据验证库，与FastAPI深度集成 |
| requests | ✅ 完全支持 | >=2.31.0 | HTTP请求库，用于SiliconFlow API调用 |
| PyPDF2 | ⚠️ 需要更新 | 建议升级到pypdf>=3.1.0 | PyPDF2已停止维护，建议迁移到pypdf |
| python-docx | ✅ 完全支持 | >=0.8.11 | Word文档处理，兼容Python 3.10 |
| python-pptx | ✅ 完全支持 | >=0.6.21 | PowerPoint处理，兼容Python 3.10 |
| ReportLab | ✅ 完全支持 | >=4.0.0 | PDF生成库，4.0+版本纯Python实现 |
| aiofiles | ✅ 完全支持 | >=23.0.0 | 异步文件操作 |
| httpx | ✅ 完全支持 | >=0.24.0 | HTTP客户端库 |
| loguru | ✅ 完全支持 | >=0.7.0 | 日志库 |
| typing-extensions | ✅ 完全支持 | >=4.0.0 | 类型注解扩展 |

### 重要更新建议

1. **PyPDF2 → pypdf 迁移**：
   - PyPDF2已停止维护，建议迁移到pypdf 3.1.0+
   - pypdf是PyPDF2的继任者，提供更好的性能和维护
   - 迁移只需要修改导入语句：`from pypdf import PdfReader`

2. **版本固定建议**：
   - 生产环境建议固定具体版本号
   - 开发环境可使用范围版本号

### Python 3.10 优势

- **长期支持**：Python 3.10将支持到2026年10月
- **性能提升**：相比3.9版本有显著性能改进
- **新特性**：支持结构化模式匹配、更好的错误消息等
- **生态兼容**：主流库都已完全支持Python 3.10
- **稳定性**：经过充分测试，适合生产环境使用

## 项目结构

```
translation.2025.09.10/
├── frontend/                    # 前端应用
│   ├── index.html              # 主页面
│   ├── assets/                 # 静态资源
│   │   ├── css/
│   │   │   └── styles.css      # 样式文件
│   │   ├── js/
│   │   │   └── script.js       # JavaScript脚本
│   │   └── images/             # 图片资源
│   ├── components/             # 组件目录
│   └── dist/                   # 构建输出
├── backend/                    # 后端服务
│   ├── main.py                 # FastAPI应用入口
│   ├── app/                    # 应用核心
│   │   ├── __init__.py
│   │   ├── config.py           # 配置管理
│   │   ├── models/             # 数据模型
│   │   │   ├── __init__.py
│   │   │   ├── file.py         # 文件模型
│   │   │   └── translation.py  # 翻译模型
│   │   ├── services/           # 业务服务
│   │   │   ├── __init__.py
│   │   │   ├── file_service.py      # 文件处理服务
│   │   │   ├── ai_service.py        # AI翻译服务
│   │   │   └── translation_service.py # 翻译业务服务
│   │   ├── api/                # API路由
│   │   │   ├── __init__.py
│   │   │   ├── upload.py       # 文件上传API
│   │   │   ├── translation.py  # 翻译API
│   │   │   └── download.py     # 文件下载API
│   │   └── utils/              # 工具函数
│   │       ├── __init__.py
│   │       ├── file_utils.py        # 文件工具
│   │       ├── document_parser.py   # 文档解析
│   │       └── document_generator.py # 文档生成
│   ├── uploads/                # 上传文件存储
│   └── outputs/                # 翻译结果存储
├── doc/                        # 项目文档
│   └── project.md              # 项目说明
├── requirements.txt            # Python依赖
└── .env.example               # 环境配置示例
```

## 功能特性

### MVP版本功能
- **文件上传**: 支持PDF、DOCX、PPTX格式文件上传
- **智能翻译**: 基于SiliconFlow DeepSeek-V3.1模型的高质量翻译
- **语言检测**: 自动识别源文档语言
- **格式保持**: 翻译后保持原文档格式和结构
- **进度跟踪**: 实时显示翻译进度
- **文件下载**: 支持翻译结果下载
- **预览功能**: 翻译完成后可预览内容

### 支持的语言
- 中文 (zh)
- 英文 (en) 
- 日文 (ja)
- 韩文 (ko)
- 法文 (fr)
- 德文 (de)
- 西班牙文 (es)
- 俄文 (ru)

### 用户界面
- 现代化的响应式设计
- 拖拽上传支持
- 实时状态反馈
- 移动端友好

## 技术栈

### 后端技术
- **框架**: FastAPI (Python)
- **AI服务**: SiliconFlow DeepSeek-V3.1
- **文档处理**: pypdf, python-docx, python-pptx
- **文档生成**: ReportLab, python-docx, python-pptx
- **异步处理**: asyncio, aiofiles
- **配置管理**: Pydantic Settings

### 前端技术
- **基础**: HTML5, CSS3, JavaScript (ES6+)
- **样式**: 原生CSS，Flexbox和Grid布局
- **响应式**: 移动优先设计
- **交互**: 原生JavaScript，无框架依赖

### 开发工具
- **API文档**: FastAPI自动生成的Swagger UI
- **环境管理**: python-dotenv
- **HTTP服务**: Uvicorn ASGI服务器

## SiliconFlow API 集成

### API 配置
项目已集成SiliconFlow API，使用DeepSeek-V3.1模型提供高质量的翻译服务。

**配置参数：**
- `AI_API_KEY`: SiliconFlow API密钥
- `AI_BASE_URL`: API端点 (默认: https://api.siliconflow.cn/v1/chat/completions)
- `AI_MODEL`: 使用的模型 (默认: Pro/deepseek-ai/DeepSeek-V3.1)

**环境变量示例：**
```bash
# AI服务配置 (SiliconFlow)
AI_API_KEY=your-siliconflow-api-key-here
# AI_BASE_URL=https://api.siliconflow.cn/v1/chat/completions
AI_MODEL=Pro/deepseek-ai/DeepSeek-V3.1
```

### API 接口详情

**请求端点：** `https://api.siliconflow.cn/v1/chat/completions`

**请求示例：**
```python
import requests

url = "https://api.siliconflow.cn/v1/chat/completions"

payload = {
    "model": "Pro/deepseek-ai/DeepSeek-V3.1",
    "thinking_budget": 4096,
    "top_p": 0.7,
    "messages": [
        {
            "content": "你是一个翻译专家",
            "role": "system"
        }
    ],
    "stream": True,
    "max_tokens": 1024,
    "enable_thinking": False,
    "temperature": 1,
    "top_k": 4,
    "frequency_penalty": 0,
    "n": 1
}

headers = {
    "Authorization": "Bearer your-api-key-here",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())
```

**支持的参数：**
- `model`: 模型名称 (Pro/deepseek-ai/DeepSeek-V3.1)
- `thinking_budget`: 思考预算 (默认: 4096)
- `top_p`: 核采样参数 (0-1)
- `messages`: 对话消息列表
- `stream`: 是否流式输出 (true/false)
- `max_tokens`: 最大输出令牌数
- `enable_thinking`: 是否启用思考模式
- `temperature`: 温度参数 (0-2)
- `top_k`: Top-K采样参数
- `frequency_penalty`: 频率惩罚 (-2 到 2)
- `n`: 生成的回复数量

### API 调用特性
- **异步处理**: 支持异步翻译请求
- **流式输出**: 支持实时流式响应
- **思考模式**: 可启用DeepSeek的思考推理能力
- **参数调优**: 丰富的生成参数控制
- **错误处理**: 完整的异常处理和重试机制
- **模型优化**: 针对翻译任务优化的提示词
- **语言检测**: 智能识别源文档语言

## 最近更新

### SiliconFlow API 集成 (最新)
- **AI服务升级**: 从OpenAI API迁移到SiliconFlow API
- **模型更新**: 使用DeepSeek-V3.1模型提供更高质量的翻译
- **配置重构**: 更新配置系统以支持新的API参数
- **依赖优化**: 移除openai依赖，使用requests库进行API调用
- **异步支持**: 保持完整的异步处理能力
- **错误处理**: 增强的异常处理和响应验证

### 项目重构为前后端分离架构
- **架构升级**: 从单体前端应用重构为前后端分离架构
- **后端服务**: 使用FastAPI构建RESTful API服务
- **AI集成**: 集成SiliconFlow DeepSeek-V3.1模型提供智能翻译服务
- **文档处理**: 实现PDF、Word、PowerPoint文件的解析和生成
- **目录重组**: 重新组织项目结构，分离前后端代码
- **依赖管理**: 创建完整的Python依赖清单
- **配置管理**: 实现环境变量配置管理

### 历史更新
- **UI重构**: 简化HTML结构，优化CSS样式
- **代码优化**: 重构JavaScript代码，提升性能

## 开发说明

### 环境要求
- **Python 3.10** (推荐版本，确保最佳兼容性)
- Node.js 16+ (可选，用于前端构建)
- SiliconFlow API Key

### 依赖包更新说明

**重要**: 项目已更新依赖包以确保Python 3.10兼容性：

1. **PyPDF2 → pypdf 迁移**:
   - 已将 `PyPDF2==3.0.1` 替换为 `pypdf>=3.1.0,<5.0.0`
   - pypdf是PyPDF2的官方继任者，提供更好的维护和性能
   - 如果你的代码中使用了PyPDF2，需要更新导入语句：
     ```python
     # 旧版本
     from PyPDF2 import PdfReader
     
     # 新版本
     from pypdf import PdfReader
     ```

2. **版本范围更新**:
   - 所有依赖包已更新为范围版本，确保安全更新
   - 主要框架版本已验证与Python 3.10兼容
   - 生产环境建议锁定具体版本号

### 快速开始

#### 1. 环境配置

**方式一：使用venv（推荐）**
```bash
# 克隆项目
git clone <repository-url>
cd translation.2025.09.10

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 验证Python版本
python --version  # 应显示 Python 3.10.x
```

**方式二：使用conda**
```bash
# 克隆项目
git clone <repository-url>
cd translation.2025.09.10

# 创建conda虚拟环境（指定Python 3.10）
conda create -n translation python=3.10

# 激活虚拟环境
conda activate translation

# 安装依赖
pip install -r requirements.txt

# 验证Python版本
python --version  # 应显示 Python 3.10.x
```

**Conda常用命令说明：**
- `conda create -n translation python=3.10` - 创建名为translation的虚拟环境
- `conda activate translation` - 激活translation环境
- `conda deactivate` - 停用当前环境
- `conda env list` - 查看所有环境
- `conda env remove -n translation` - 删除translation环境

#### 2. 配置环境变量
```bash
# 复制环境配置文件
cp .env.example .env

# 编辑 .env 文件，填入你的 SiliconFlow API Key
# AI_API_KEY=your-siliconflow-api-key-here
```

#### 3. 启动后端服务
```bash
cd backend
python main.py
```

#### 4. 访问应用
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/health
- 前端页面: http://localhost:8000/static/index.html

### API接口

#### 文件上传
- `POST /api/upload/` - 上传单个文件
- `POST /api/upload/batch` - 批量上传文件
- `GET /api/upload/info/{file_id}` - 获取文件信息
- `DELETE /api/upload/{file_id}` - 删除文件

#### 翻译服务
- `POST /api/translation/start` - 开始翻译任务
- `GET /api/translation/status/{task_id}` - 获取翻译状态
- `GET /api/translation/tasks` - 获取所有任务
- `GET /api/translation/languages` - 获取支持的语言

#### 文件下载
- `GET /api/download/{task_id}` - 下载翻译结果
- `GET /api/preview/{task_id}` - 预览翻译内容

### 本地开发
1. 确保后端服务正在运行
2. 前端文件通过FastAPI静态文件服务提供
3. 也可以使用独立的HTTP服务器运行前端

### 代码规范

#### 后端规范
- 遵循PEP 8 Python代码规范
- 使用类型注解提高代码可读性
- API接口遵循RESTful设计原则
- 异步编程模式处理I/O密集型操作

#### 前端规范
- 使用语义化的HTML标签
- CSS采用BEM命名规范
- JavaScript使用现代ES6+语法
- 保持代码简洁和可维护性

### 部署说明

#### 生产环境部署
1. 设置生产环境变量
2. 使用Gunicorn或类似WSGI服务器
3. 配置反向代理(Nginx)
4. 设置SSL证书
5. 配置日志和监控

#### Docker部署(可选)
```dockerfile
# 后续可添加Dockerfile支持容器化部署
```

## 技术架构

### 系统架构图
```
┌─────────────┐    HTTP/REST    ┌─────────────┐
│   前端UI    │ ──────────────→ │  FastAPI    │
│  (静态页面)  │                 │   后端服务   │
└─────────────┘                 └─────────────┘
                                       │
                                       ▼
                                ┌─────────────┐
                                │ SiliconFlow │
                                │   API服务   │
                                └─────────────┘
```

### 数据流程
1. 用户上传文件 → 文件验证和存储
2. 创建翻译任务 → 文档解析
3. 调用AI服务 → 内容翻译
4. 生成目标文档 → 提供下载

## 版本历史

- **v1.0.0** - MVP版本发布
  - 前后端分离架构
  - 基础翻译功能
  - 支持PDF、DOCX、PPTX格式
  - SiliconFlow DeepSeek-V3.1集成
- **v0.2** - UI重构，优化用户体验
- **v0.1** - 初始版本，基础功能实现

## 未来规划

### 短期目标
- [ ] 添加用户认证和授权
- [ ] 实现翻译历史记录
- [ ] 优化大文件处理性能
- [ ] 添加更多文件格式支持

### 长期目标
- [ ] 支持批量翻译
- [ ] 集成更多AI翻译服务
- [ ] 实现协作翻译功能
- [ ] 移动端应用开发

---

*最后更新: 2025年1月*  
*项目版本: v1.0.0 MVP*