from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessageChunk, AIMessage
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langgraph.checkpoint.sqlite import SqliteSaver
from app.common.logger import logger
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

# Web 搜索工具 — 用于搜索产品市场信息
tavily = TavilySearch(max_results=15, topic="general")

# 多模态模型
model = init_chat_model(
    model="qwen3-omni-flash",
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_BASE_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY")
)

# 初始化 checkpointer（会话记忆）
checkpointer = SqliteSaver(sqlite3.connect("db/product_agent.db", check_same_thread=False))
checkpointer.setup()

# Agent 系统提示词
system_prompt = """
你是一名资深跨境电商选品分析师。用户会上传一张产品图片，请严格按照以下流程操作：

1. 图片识别与产品定位：
   - 仔细分析图片中的产品，识别产品名称、品类、材质、外观特征、包装等
   - 判断该产品适合的目标市场（欧美/东南亚/日韩/中东/拉美等）
   - 整理出"产品基础信息卡"

2. 市场调研（调用 web_search）：
   - 搜索该产品在主流跨境电商平台（Amazon/Wish/Shopee/Lazada/Temu等）的售价区间
   - 搜索该产品的爆款卖点和用户痛点
   - 搜索目标市场的文化偏好和消费习惯
   - 搜索竞品差评中的改进机会

3. 卖点提炼与竞争力分析：
   - 从"功能卖点"、"情感卖点"、"场景卖点"三个维度提炼核心卖点
   - 分析差异化竞争优势
   - 为每个卖点标注优先级（S/A/B 级）

4. 生成详情页模板：
   - 输出一份完整的英文产品详情页（Product Detail Page）模板
   - 包含：标题、价格策略建议、核心卖点区、产品参数表、场景图建议、A+ Content 文案、FAQ、Reviews 引导区
   - 同时输出一份中文卖点速览表
   - 模板要可直接用于 Amazon Listing 或 Shopify 产品页

请严格按流程执行，每个环节必须先调用 web_search 获取真实数据，搜索不到时才可根据经验补充。
"""

# 创建 Agent
agent = create_agent(
    model=model,
    tools=[tavily],
    checkpointer=checkpointer,
    system_prompt=system_prompt
)


async def analyze_product(prompt: str, image_url: str, thread_id: str):
    """调用 Agent 分析产品"""
    logger.info(f"[选品分析] prompt={prompt}, image={image_url}, thread_id={thread_id}")

    try:
        if not image_url or image_url.strip() == "":
            message = HumanMessage(content=prompt)
        else:
            message = HumanMessage(content=[
                {"type": "image", "url": image_url},
                {"type": "text", "text": prompt}
            ])

        for chunk, metadata in agent.stream(
            {"messages": [message]},
            {"configurable": {"thread_id": thread_id}},
            stream_mode="messages"
        ):
            if isinstance(chunk, AIMessageChunk) and chunk.content:
                yield chunk.content

    except Exception as e:
        logger.error(f"[选品分析错误] {e}")
        yield "分析失败，请检查图片链接是否有效，或稍后重试。"


def clear_messages(thread_id: str):
    """清空会话"""
    logger.info(f"清空会话 thread_id={thread_id}")
    checkpointer.delete_thread(thread_id)


def get_messages(thread_id: str) -> list[dict[str, str]]:
    """获取会话历史"""
    checkpoint = checkpointer.get({"configurable": {"thread_id": thread_id}})
    if not checkpoint:
        return []

    channel_values = checkpoint.get("channel_values")
    if not channel_values:
        return []

    messages = channel_values.get("messages", [])
    if not messages:
        return []

    result = []
    for msg in messages:
        if not msg.content:
            continue
        if isinstance(msg, HumanMessage):
            result.append({"role": "user", "content": msg.content})
        elif isinstance(msg, AIMessage):
            result.append({"role": "assistant", "content": msg.content})

    return result
