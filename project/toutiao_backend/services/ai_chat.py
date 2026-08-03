"""
AI 服务层
封装 DeepSeek 大模型的流式与非流式调用
"""
import json
import logging

import httpx
from fastapi import HTTPException

from config.AI_config import AI_CONFIG

logger = logging.getLogger(__name__)


def extract_content_from_sse(line: str) -> str:
    """
    从 stream_deepseek 产出的 SSE 数据行中提取 AI 回复文本。
    用于流式结束后把完整回复落库。
    形如: data: {"choices":[{"delta":{"content":"..."}}]}
    """
    if not line.startswith("data: "):
        return ""
    data = line[len("data: "):].strip()
    if data == "[DONE]":
        return ""
    try:
        obj = json.loads(data)
    except json.JSONDecodeError:
        return ""
    if "error" in obj:
        return ""
    choices = obj.get("choices") or []
    if not choices:
        return ""
    return (choices[0].get("delta") or {}).get("content") or ""


async def stream_deepseek(messages: list[dict], model: str, temperature: float, max_tokens: int):
    """
    调用 DeepSeek API 并逐块产出 SSE 数据
    使用 httpx 异步客户端进行流式请求
    """
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {AI_CONFIG['api_key']}",
    }

    async with httpx.AsyncClient(timeout=httpx.Timeout(AI_CONFIG["timeout"])) as client:
        try:
            async with client.stream(
                "POST",
                AI_CONFIG["api_endpoint"],
                json=payload,
                headers=headers,
            ) as response:
                if response.status_code != 200:
                    # 读取错误信息
                    error_body = await response.aread()
                    logger.error(f"DeepSeek API error: {response.status_code} - {error_body}")
                    # 向前端发送错误事件
                    error_msg = f"AI 服务返回错误 (HTTP {response.status_code})"
                    try:
                        err = json.loads(error_body)
                        error_msg = err.get("error", {}).get("message", error_msg)
                    except json.JSONDecodeError:
                        pass
                    yield f"data: {json.dumps({'error': error_msg})}\n\n"
                    yield "data: [DONE]\n\n"
                    return

                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        # 直接透传 SSE 数据给前端
                        yield f"{line}\n\n"
                    elif line.strip() == "":
                        # 空行，在 SSE 中用于分隔，直接透传
                        pass

        except httpx.TimeoutException:
            logger.error("DeepSeek API request timed out")
            yield f"data: {json.dumps({'error': 'AI 服务请求超时，请稍后重试'})}\n\n"
            yield "data: [DONE]\n\n"
        except httpx.ConnectError:
            logger.error("Failed to connect to DeepSeek API")
            yield f"data: {json.dumps({'error': '无法连接到 AI 服务，请检查网络'})}\n\n"
            yield "data: [DONE]\n\n"


async def call_deepseek_non_stream(messages: list[dict], model: str, temperature: float, max_tokens: int) -> dict:
    """
    非流式调用 DeepSeek API（作为降级方案）
    """
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {AI_CONFIG['api_key']}",
    }

    async with httpx.AsyncClient(timeout=httpx.Timeout(AI_CONFIG["timeout"])) as client:
        response = await client.post(
            AI_CONFIG["api_endpoint"],
            json=payload,
            headers=headers,
        )
        if response.status_code != 200:
            error_body = response.json() if response.headers.get("content-type") == "application/json" else {}
            error_msg = error_body.get("error", {}).get("message", f"AI 服务返回错误 (HTTP {response.status_code})")
            raise HTTPException(status_code=response.status_code, detail=error_msg)
        return response.json()
