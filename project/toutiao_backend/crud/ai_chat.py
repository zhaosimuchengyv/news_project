import json

from sqlalchemy.ext.asyncio import AsyncSession

from models.ai_chat import AiChat


#保存AI对话记录
async def save_ai_chat(db: AsyncSession, user_id: int, messages: list, response: str):
    """
    保存一条 AI 对话记录
    :param db: 数据库会话
    :param user_id: 用户ID
    :param messages: 对话消息列表 [{role, content}, ...]
    :param response: AI 回复内容
    :return: 保存的记录
    """
    record = AiChat(
        user_id=user_id,
        # 消息列表序列化为 JSON 字符串存入 TEXT 字段
        message=json.dumps(messages, ensure_ascii=False),
        response=response,
    )
    db.add(record)
    # 先flush，立即执行INSERT，事务不关闭（由 get_db 的 session.begin() 统一提交）
    await db.flush()
    return record
