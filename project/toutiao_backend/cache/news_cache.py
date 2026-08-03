#新闻相关的缓存方法
from typing import List, Dict, Any
from config.Redis_conf import get_json, set_string

CATEGORIES_KEY = "news:categories"
#获取新闻分类缓存
async def get_categories_cache():
    return await get_json(CATEGORIES_KEY)
#写入新闻分类方法: 缓存的数据，过期时间
#分类、配置7200;列表:600;详情:1800;验证码:120。数据越稳定，缓存越持久
async def set_categories_cache(data: List[Dict[str, Any]], expire_time: int = 7200):
    return await set_string(CATEGORIES_KEY, data, expire_time)


#获取新闻列表缓存
async def get_news_list_cache(category_id: int, page: int, page_size: int):
    category_part = category_id if category_id else "all"
    return await get_json(f"new_list:{category_part}:{page}:{page_size}")

#写入缓存-新闻列表 key = new_list:category_id:page:pageSize
async def set_news_list_cache(category_id: int, page: int, page_size: int,
                              data: List[Dict[str, Any]], expire_time: int = 600):
    category_part = category_id if category_id else "all"
    return await set_string(f"new_list:{category_part}:{page}:{page_size}", data, expire_time)