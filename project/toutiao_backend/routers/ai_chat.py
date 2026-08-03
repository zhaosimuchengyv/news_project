"""
AI 问答路由
提供 SSE 流式聊天接口，后端代理调用 DeepSeek 大模型，并把对话记录落库
"""
import logging

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from config.AI_config import AI_CONFIG
from config.DataBase_config import AsyncSessionLocal
from crud.ai_chat import save_ai_chat
from models.ai_chat import ChatRequest
from models.users import User
from services.ai_chat import stream_deepseek, extract_content_from_sse
from utils.auth import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/ai", tags=["AI问答"])


# ---- 路由端点 ----
@router.post("/chat")
async def ai_chat(
        request: ChatRequest,
        user: User = Depends(get_current_user),
):
    """
    AI 聊天接口（SSE 流式响应）

    请求头：Authorization: Bearer <token>
    请求体：
    {
        "messages": [
            {"role": "user", "content": "你好"},
            {"role": "assistant", "content": "你好！有什么可以帮助你的？"},
            {"role": "user", "content": "介绍一下 Python"}
        ],
        "model": "deepseek-v4-flash",       // 可选
        "temperature": 0.7,                  // 可选
        "max_tokens": 4096                   // 可选
    }

    响应：SSE 流，每行为 data: {"choices":[{"delta":{"content":"..."}}]}
    结束标记：data: [DONE]

    对话记录（messages + AI回复）在流结束后写入 ai_chat 表
    """
    # 使用配置默认值
    model = request.model or AI_CONFIG["model"]
    temperature = request.temperature if request.temperature is not None else AI_CONFIG["temperature"]
    max_tokens = request.max_tokens or AI_CONFIG["max_tokens"]

    # 将 Pydantic 模型转为 dict
    messages = [msg.model_dump() for msg in request.messages]

    logger.info(f"AI Chat request: user={user.id}, {len(messages)} messages, model={model}")

    async def event_stream():
        # 收集 AI 回复的完整文本，流结束后落库
        collected: list[str] = []
        async for line in stream_deepseek(messages, model, temperature, max_tokens):
            piece = extract_content_from_sse(line)
            if piece:
                collected.append(piece)
            yield line

        if collected:
            response_text = "".join(collected)
            try:
                # 流式响应期间请求级会话的生命周期在不同 FastAPI 版本表现不一，
                # 这里用独立会话落库更稳妥，不依赖请求会话
                async with AsyncSessionLocal() as session:
                    async with session.begin():
                        await save_ai_chat(session, user.id, messages, response_text)
                logger.info(f"AI 对话已保存: user={user.id}, response_len={len(response_text)}")
            except Exception:
                logger.exception("保存 AI 对话记录失败")

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # 禁用 Nginx 缓冲
        },
    )
