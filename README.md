<div align="center">
  <img src="resources/agent.png" alt="Personal Chief Logo" width="120" />

  # 私厨 · Personal Chief

  <p>
    <em>拍一张食材照片，AI 私人厨师为你量身定制食谱</em>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white" alt="Python 3.14" />
    <img src="https://img.shields.io/badge/FastAPI-0.136-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/LangGraph-1.1-1C3C3C?logo=langchain&logoColor=white" alt="LangGraph" />
    <img src="https://img.shields.io/badge/Next.js-15-black?logo=next.js&logoColor=white" alt="Next.js" />
    <img src="https://img.shields.io/badge/Qwen3-Omni--Flash-615ced" alt="Qwen3 Omni Flash" />
    <img src="https://img.shields.io/badge/license-MIT-green" alt="License MIT" />
  </p>
</div>

---

## 项目简介

**私厨 (Personal Chief)** 是一个基于 LangGraph 多模态 AI Agent 的智能食谱推荐系统。你只需**拍照上传手边食材**，AI 会自动识别食材、评估新鲜度，并通过联网搜索为你推荐最佳食谱方案。

核心工作流：

```
拍照食材  →  多模态识别  →  Web 搜索食谱  →  营养/难度评分  →  结构化推荐报告
```

系统会对每个候选食谱从**营养价值**和**制作难度**两个维度进行量化打分，按得分排序，优先推荐既营养又简单易做的菜品。

## 功能特性

- **多模态食材识别** — 基于 Qwen3-Omni-Flash，支持图片 + 文字混合输入
- **智能食谱搜索** — 集成 Tavily Search，实时查询互联网食谱资源
- **多维度评分排序** — 营养价值 + 制作难度双维度量化
- **流式对话体验** — Server-Sent Events (SSE) 实时流式输出
- **会话记忆** — SQLite 持久化历史记录，支持多轮对话上下文
- **简洁前端** — Next.js 静态导出，响应式设计
- **微信接入** — 通过 cc-connect 桥接，微信内直接对话

## 项目结构

```
langchain_project/
├── app/
│   ├── main.py                  # FastAPI 应用入口 + CORS + 静态文件挂载
│   ├── agents/
│   │   └── personal_chief.py    # LangGraph Agent：识别 → 搜索 → 评分 → 输出
│   ├── api/v1/
│   │   ├── chat.py              # 对话 API（流式/历史/清空）
│   │   └── oss.py               # OSS 上传签名 API
│   ├── models/
│   │   └── schemas.py           # Pydantic 数据模型
│   ├── common/
│   │   └── logger.py            # 日志配置
│   ├── db/                      # SQLite 数据库
│   └── static/                  # Next.js 前端静态资源
├── notebook/                    # Jupyter 学习笔记
│   ├── 1.1_OpenAI.ipynb
│   ├── 2.1_helloworld.ipynb
│   ├── 2.2_models.ipynb
│   ├── 2.3_messages.ipynb
│   ├── 2.4_prompt.ipynb
│   ├── 2.5_tools.ipynb
│   ├── 2.6_memory.ipynb
│   └── 2.7_实战.ipynb
├── resources/                   # 图片资源 & 数据库
├── langgraph.json               # LangGraph CLI 配置
├── pyproject.toml               # 项目依赖 (uv)
└── uv.lock
```

## 技术栈

| 层级 | 技术 | 说明 |
|---|---|---|
| **AI 模型** | Qwen3-Omni-Flash (DashScope) | 多模态大模型，支持图/文/音 |
| **Agent 框架** | LangGraph 1.1 | 状态图驱动的 Agent 编排 |
| **记忆** | LangGraph SQLite Checkpoint | 会话持久化 & 历史回溯 |
| **搜索工具** | Tavily Search | 实时互联网食谱检索 |
| **后端** | FastAPI 0.136 + Uvicorn | 高性能异步 API |
| **前端** | Next.js 15 (静态导出) | Turbopack 构建 |
| **OSS** | Alibaba Cloud OSS v2 | 图片上传存储 |
| **包管理** | uv | 极速 Python 依赖管理 |

## 架构图

<div align="center">
  <img src="resources/agent-flow2.png" alt="Agent Flow" width="700" />
</div>

## 快速开始

### 环境要求

- Python >= 3.14
- uv（推荐）或 pip

### 安装

```bash
# 克隆项目
git clone https://github.com/Kele9/langchain-project.git
cd langchain-project

# 安装依赖
uv sync

# 配置环境变量
cp .env.example .env
# 编辑 .env 填入 API Key:
#   DASHSCOPE_API_KEY=your_dashscope_api_key
#   DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
#   TAVILY_API_KEY=your_tavily_api_key
#   OSS_ACCESS_KEY_ID=your_oss_access_key
#   OSS_ACCESS_KEY_SECRET=your_oss_secret
```

### 启动服务

```bash
# 方式一：直接启动
python -m app.main

# 方式二：LangGraph CLI
langgraph dev
```

访问 **http://localhost:8001** 打开前端界面。

### API 端点

| Method | Path | 说明 |
|---|---|---|
| `POST` | `/api/v1/chat/stream` | 流式对话，SSE 实时输出 |
| `GET` | `/api/v1/chat/messages?thread_id=xxx` | 获取会话历史 |
| `DELETE` | `/api/v1/chat/messages?thread_id=xxx` | 清空会话历史 |
| `POST` | `/api/v1/oss/upload-signature` | 获取 OSS 上传签名 |

**对话请求示例：**

```json
{
  "message": "帮我看看这些食材能做什么菜？",
  "image_url": "https://oss.example.com/ingredients.jpg",
  "thread_id": "user_session_001"
}
```

## Agent 工作流程

```
User Message (Text + Image)
       │
       ▼
┌─────────────────┐
│  1. 食材识别评估   │  ← Qwen3-Omni-Flash 多模态
│  整理可用食材清单   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. 智能食谱检索   │  ← Tavily Web Search
│  联网搜索候选食谱   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. 多维度评分    │  ← Agent 自主评估
│  营养 × 难度     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. 结构化输出    │  ← 排序 + 推荐理由 + 图片
│  完整推荐报告     │
└─────────────────┘
```

## 微信接入

本项目已配置 [cc-connect](https://github.com/chenhg5/cc-connect) 桥接，支持在**个人微信**中直接使用 AI 私厨：

1. 安装 cc-connect: `npm install -g cc-connect`
2. 微信扫码绑定: `cc-connect weixin setup --project langchain-project`
3. 启动服务: `cc-connect -config ~/.cc-connect/config.toml`

微信内支持的命令：`/new` `/list` `/history` `/mode` `/help`

## 学习路径

`notebook/` 目录包含从零到一的 LangChain 学习笔记：

1. **1.1 OpenAI** — OpenAI SDK 基础
2. **2.1 Hello World** — LangChain 入门
3. **2.2 Models** — 模型调用与切换
4. **2.3 Messages** — 消息结构与流式输出
5. **2.4 Prompt** — 提示词工程
6. **2.5 Tools** — 工具调用
7. **2.6 Memory** — 会话记忆
8. **2.7 实战** — 完整 Agent 开发

## 许可证

MIT License © 2025 Kele9

---

<div align="center">
  <sub>Built with LangChain · LangGraph · FastAPI · Qwen</sub>
</div>
