import json
from typing import Any

import redis.asyncio as redis

#创建 Redis 的连接对象
redis_client = redis.Redis(
    host='localhost',  # Redis 服务器的主机名或 IP 地址
    port=6379,   # Redis 端口号
    db=0,  # 选择数据库的编号
    decode_responses=True,  # 将字节数据解码为字符串
    protocol=2  # 强制使用 RESP2 协议，兼容 Redis 5.x（5.0 不支持 RESP3 的 HELLO 命令）
)

#设置 和 读取（字符串和列表或字典）
#读取字符串
async def get_string(key: str):
    # return await redis_client.get(key)
    try:
        return await redis_client.get(key)
    except Exception as e:
        print(f"获取缓存失败: {e}")
        return None
#读取：列表或字典 "[{}]"
async def get_json(key: str):
    try:
        data = await redis_client.get(key)
        if data:
            return json.loads(data) #解析 JSON 数据
    except Exception as e:
        print(f"获取 JSON 缓存失败: {e}")
        return None

#设置缓存
async def set_string(key: str, value: Any, expire_time: int = 3600):
    try:
        if isinstance(value, (dict,list)):
            value = json.dumps(value,ensure_ascii=False) #转换为 JSON 字符串,ensure_ascii=False 保留中文
        await redis_client.set(key, value, expire_time)
        return True
    except Exception as e:
        print(f"设置缓存失败: {e}")
        return False
