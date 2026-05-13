from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.models.schemas import ProductRequest
from app.agents.product_agent import analyze_product, get_messages, clear_messages

router = APIRouter()


@router.post("/chat/stream")
async def chat_endpoint(request: ProductRequest):
    """流式产品分析"""
    prompt = request.message
    if request.target_market:
        prompt = f"目标市场：{request.target_market}\n{request.message}"

    return StreamingResponse(
        analyze_product(prompt, request.image_url, request.thread_id),
        media_type="text/event-stream"
    )


@router.get("/chat/messages")
async def get_chat_messages(thread_id: str):
    """获取会话历史"""
    messages = get_messages(thread_id)
    return {"messages": messages}


@router.delete("/chat/messages")
async def clear_chat_messages(thread_id: str):
    """清空会话历史"""
    clear_messages(thread_id)
    return {"success": True}
