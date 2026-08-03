/**
 * API配置文件
 * 包含API基础URL和AI问答功能所需的API参数
 */

// API基础URL配置
export const apiConfig = {
  // 后端API基础URL
  baseURL: 'http://127.0.0.1:8000',

  // AI聊天接口（由后端代理调用大模型，API Key 不暴露给前端）
  aiChatURL: 'http://127.0.0.1:8000/api/ai/chat',
}
