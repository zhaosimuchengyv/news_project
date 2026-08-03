"""
AI 大模型配置文件
包含 DeepSeek API 的地址、密钥和模型配置
"""
import os

# DeepSeek API 配置
AI_CONFIG = {
    # DeepSeek API 地址 (chat completions 端点)
    "api_endpoint": os.getenv(
        "DEEPSEEK_API_ENDPOINT",
        "https://api.deepseek.com/v1/chat/completions"
    ),
    # API Key (从环境变量读取，提供默认值仅用于开发)
    "api_key": os.getenv(
        "DEEPSEEK_API_KEY",
    ),
    # 使用的模型
    "model": os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash"),
    # 请求超时（秒）
    "timeout": int(os.getenv("AI_REQUEST_TIMEOUT", "120")),
    # 最大 token 数
    "max_tokens": int(os.getenv("AI_MAX_TOKENS", "4096")),
    # 温度参数
    "temperature": float(os.getenv("AI_TEMPERATURE", "0.7")),
}
