<div align="center">
  <img src="resources/agent.png" alt="Product Scout Logo" width="120" />

  # Product Scout · 跨境电商智能选品

  <p>
    <em>拍照即分析 — AI 驱动产品卖点提炼与详情页生成</em>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/FastAPI-0.136-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/LangGraph-1.1-1C3C3C?logo=langchain&logoColor=white" alt="LangGraph" />
    <img src="https://img.shields.io/badge/Qwen3-Omni--Flash-615ced" alt="Qwen3" />
    <img src="https://img.shields.io/badge/license-MIT-green" alt="License" />
    <img src="https://img.shields.io/badge/version-2.0.0-blue" alt="Version" />
  </p>
</div>

---

## 项目简介

**Product Scout** 是一个基于 LangGraph 多模态 AI Agent 的跨境电商智能选品工具。只需**上传一张产品图片**，AI 会自动：

- **识别产品** — 品类、材质、外观特征、目标市场定位
- **市场调研** — 实时搜索 Amazon/Wish/Shopee/Temu 等平台售价与爆款趋势
- **卖点提炼** — 从功能卖点、情感卖点、场景卖点三个维度深度分析
- **生成详情页** — 输出完整英文 Product Detail Page 模板 + 中文卖点速览表

```
产品图片 → 多模态识别 → Web 市场调研 → 三维卖点提炼 → 详情页模板输出
```

## 页面预览

<div align="center">
  <img src="resources/f0c51e45-fe42-4f6d-80de-1e6331740b5a.png" alt="Screenshot" width="700" />
</div>

## 功能特性

- **多模态产品识别** — Qwen3-Omni-Flash，支持图片 + 文字混合输入
- **实时市场调研** — 集成 Tavily Search，搜索全球电商平台产品信息
- **三维卖点提炼** — 功能卖点 / 情感卖点 / 场景卖点 + S/A/B 优先级
- **详情页自动生成** — 英文 Listing 模板，含标题、参数表、A+ Content、FAQ
- **目标市场适配** — 欧美 / 东南亚 / 日韩 / 中东 / 拉美 / 全球
- **流式输出** — SSE 实时流式，逐字呈现分析结果
- **会话管理** — SQLite 持久化，支持多轮分析与历史回溯
- **现代 UI** — 深色专业面板，卡片布局，响应式设计

## 项目结构

```
langchain_project/
├── app/
│   ├── main.py                     # FastAPI 应用入口
│   ├── agents/
│   │   ├── product_agent.py        # 选品 Agent：识别 → 搜索 → 卖点 → 详情页
│   │   └── personal_chief.py       # (旧) 私厨 Agent
│   ├── api/v1/
│   │   ├── chat.py                 # 产品分析 API（流式/历史/清空）
│   │   └── oss.py                  # OSS 上传签名 API
│   ├── models/
│   │   └── schemas.py              # Pydantic 数据模型
│   ├── common/
│   │   └── logger.py               # 日志配置
│   ├── db/                         # SQLite 数据库
│   └── static/
│       └── index.html              # 前端 SPA（全新设计）
├── notebook/                       # Jupyter 学习笔记
├── resources/                      # 图片资源
├── langgraph.json                  # LangGraph 配置
├── pyproject.toml                  # 项目依赖 (uv)
└── uv.lock
```

## 技术栈

| 层级 | 技术 | 说明 |
|---|---|---|
| **AI 模型** | Qwen3-Omni-Flash (DashScope) | 多模态大模型 |
| **Agent 框架** | LangGraph 1.1 | 状态图 Agent 编排 |
| **记忆** | SQLite Checkpoint | 会话持久化 |
| **搜索** | Tavily Search | 实时电商市场数据 |
| **后端** | FastAPI 0.136 + Uvicorn | 异步 API |
| **前端** | Vanilla HTML/CSS/JS | 零构建步骤 SPA |
| **包管理** | uv | Python 依赖管理 |

## 快速开始

### 环境要求

- Python >= 3.14
- uv（推荐）

### 安装

```bash
git clone https://github.com/Kele9/langchain-project.git
cd langchain-project
uv sync
```

### 配置环境变量

创建 `.env` 文件：

```env
DASHSCOPE_API_KEY=your_dashscope_api_key
DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
TAVILY_API_KEY=your_tavily_api_key
```

### 启动

```bash
python -m app.main
# 访问 http://localhost:8001
```

## API

| Method | Path | 说明 |
|---|---|---|
| `POST` | `/api/v1/chat/stream` | 流式产品分析 |
| `GET` | `/api/v1/chat/messages?thread_id=xxx` | 获取会话历史 |
| `DELETE` | `/api/v1/chat/messages?thread_id=xxx` | 清空会话 |

**请求示例：**

```json
{
  "message": "分析这款产品",
  "image_url": "https://oss.example.com/product.jpg",
  "thread_id": "session_001",
  "target_market": "欧美"
}
```

## Agent 工作流

```
User Input (Image + Text)
       │
       ▼
┌──────────────────┐
│ 1. 产品识别定位    │  ← Qwen3-Omni-Flash 多模态
│ 品类/材质/目标市场  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 2. 市场调研       │  ← Tavily Web Search
│ 全网售价/爆款/竞品  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 3. 三维卖点提炼    │  ← Agent 深度分析
│ 功能/情感/场景+S/A/B│
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 4. 详情页生成     │
│ 英文Listing +     │
│ 中文速览表        │
└──────────────────┘
```

## 微信接入

支持通过 [cc-connect](https://github.com/chenhg5/cc-connect) 桥接至个人微信：

```bash
npm install -g cc-connect
cc-connect weixin setup --project langchain-project
cc-connect -config ~/.cc-connect/config.toml
```

## 许可证

MIT License © 2025 Kele9

---

<div align="center">
  <sub>Built with LangChain · LangGraph · FastAPI · Qwen Omni</sub>
</div>
