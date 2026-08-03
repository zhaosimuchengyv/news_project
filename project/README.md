# 新闻资讯 App（前后端分离）

一个完整的**新闻资讯类移动端 Web 应用**，包含前端（Vue 3 + Vant）与后端（FastAPI）两个子项目，支持新闻浏览、分类、收藏、浏览历史、AI 智能问答等功能。

```
E:\py学习\project\
├── xwzx-news         # 前端（Vue 3 移动端应用）
└── toutiao_backend   # 后端（FastAPI REST API）
```

---

## 一、项目简介

面向移动端的新闻资讯应用，采用前后端分离架构：

- **前端**：Vue 3 单页应用（SPA），基于 Vant 4 移动端组件库，支持多语言（vue-i18n）与暗色主题
- **后端**：FastAPI 异步框架，SQLAlchemy 2.0 异步 ORM，MySQL 存储，Redis 缓存，并接入 DeepSeek 大模型提供 AI 智能问答（SSE 流式输出）

### 功能特性

| 模块 | 功能 |
|------|------|
| 用户 | 注册、登录、个人信息查看/修改、修改密码 |
| 新闻 | 分类浏览、新闻列表（分页）、新闻详情（浏览量+1）、相关推荐 |
| 收藏 | 收藏/取消收藏新闻、收藏列表（分页）、检查收藏状态 |
| 浏览历史 | 记录浏览、历史列表、单条删除、清空历史 |
| AI 问答 | 调用 DeepSeek 大模型，SSE 流式对话，对话记录落库 |
| 其他 | 多语言（中/英）、暗色主题切换、移动端适配 |

---

## 二、技术栈

### 前端 `xwzx-news`

| 技术 | 说明 |
|------|------|
| Vue 3 | 组合式 API（`<script setup>`） |
| Vite 7 | 构建工具 |
| Vant 4 | 移动端 UI 组件库 |
| Pinia 3 | 状态管理（持久化到 localStorage） |
| Vue Router 4 | 前端路由 |
| Axios | HTTP 请求 |
| vue-i18n | 国际化（多语言） |
| marked + DOMPurify | Markdown 渲染与 XSS 防护 |

### 后端 `toutiao_backend`

| 技术 | 说明 |
|------|------|
| FastAPI | 高性能异步 Web 框架 |
| SQLAlchemy 2.0 | 异步 ORM（async 模式） |
| MySQL + aiomysql | 关系型数据库存储 |
| Redis | 缓存（分类、新闻列表） |
| httpx | 异步调用 DeepSeek API |
| DeepSeek | AI 大模型（SSE 流式输出） |

---

## 三、项目结构

### 前端结构

```
xwzx-news/
├── src/
│   ├── config/api.js        # API 地址配置
│   ├── router/index.js      # 路由配置
│   ├── store/               # Pinia 状态
│   │   ├── user.js          # 用户/Token
│   │   ├── modules/         # favorite / history 模块
│   │   ├── language.js      # 语言
│   │   └── theme.js         # 主题
│   └── views/               # 页面
│       ├── Home.vue         # 首页（新闻列表）
│       ├── Category.vue     # 分类
│       ├── NewsDetail.vue   # 新闻详情
│       ├── Favorite.vue     # 我的收藏
│       ├── History.vue      # 浏览历史
│       ├── AIChat.vue       # AI 问答
│       ├── Login.vue        # 登录
│       ├── Register.vue     # 注册
│       ├── My.vue           # 我的
│       ├── Profile.vue      # 个人信息
│       └── Settings.vue     # 设置
```

### 后端结构

```
toutiao_backend/
├── main.py              # 应用入口（注册路由、异常处理、CORS）
├── routers/             # 路由层（HTTP 接口）
│   ├── users.py         # 用户接口
│   ├── news.py          # 新闻接口
│   ├── favorite.py      # 收藏接口
│   ├── history.py       # 历史接口
│   └── ai_chat.py       # AI 问答接口
├── services/            # 服务层（外部 API 调用）
│   └── ai_chat.py       # DeepSeek 流式/非流式调用
├── crud/                # 数据库操作层
├── models/              # ORM 模型（User/News/Favorite/History/AiChat...）
├── schemas/             # Pydantic 请求/响应模型
├── cache/               # Redis 缓存方法
├── config/              # 配置（数据库/Redis/AI）
├── utils/               # 工具（鉴权/响应/加密/异常）
└── API接口规范文档.md    # 后端接口详细文档
```

### 后端分层架构

```
前端 (xwzx-news)
   │  HTTP / JSON / SSE
   ▼
routers/   ← 参数校验、鉴权、响应包装
   │
   ├──► services/   ← 外部服务调用（DeepSeek AI）
   │
   └──► crud/       ← 数据库增删改查
           │
           ▼
        models/ (SQLAlchemy ORM) ──► MySQL
           │
        cache/ (Redis 缓存)     ──► Redis
```

---

## 四、快速开始

### 环境要求

| 依赖 | 版本建议 |
|------|---------|
| Python | 3.9+ |
| Node.js | 18+ |
| MySQL | 5.7+（本项目用 8.0） |
| Redis | 建议 6.0+（见下方"常见问题"） |

### 第 1 步：准备数据库

1. 创建 MySQL 数据库（默认配置为 `root/123456`，`news_app`，编码 `utf8mb4`）：

```sql
CREATE DATABASE IF NOT EXISTS news_app DEFAULT CHARSET utf8mb4;
```

2. 创建以下数据表（表结构与 `models/` 中 ORM 模型一一对应）：

| 表名 | 说明 |
|------|------|
| `user` | 用户表 |
| `user_token` | 用户登录令牌表 |
| `news_category` | 新闻分类表 |
| `news` | 新闻表 |
| `favorite` | 收藏表 |
| `history` | 浏览历史表 |
| `ai_chat` | AI 对话记录表 |

> 后端默认不会自动建表，需手动执行建表 SQL 或用数据库工具创建。

3. 准备 Redis（默认 `localhost:6379`，`db=0`）

### 第 2 步：启动后端

```bash
cd toutiao_backend

# 创建虚拟环境（首次）
python -m venv .venv

# 激活虚拟环境
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 安装依赖
pip install fastapi uvicorn[standard] sqlalchemy aiomysql redis httpx pydantic

# 启动服务（开发模式，自动重载）
uvicorn main:app --reload --port 8000
```

启动后：

- 接口地址：`http://127.0.0.1:8000`
- Swagger 文档：`http://127.0.0.1:8000/docs`
- 数据库连接默认配置：`mysql+aiomysql://root:123456@localhost:3306/news_app`（如需修改，编辑 `config/DataBase_config.py`）

### 第 3 步：配置 DeepSeek API Key（可选，AI 问答需要）

AI 问答功能通过环境变量读取 API Key，**不配置则 AI 问答无法使用**，其余功能不受影响。

```bash
# Windows (PowerShell)
$env:DEEPSEEK_API_KEY = "sk-你的APIKey"

# Windows (CMD)
set DEEPSEEK_API_KEY=sk-你的APIKey

# macOS / Linux
export DEEPSEEK_API_KEY="sk-你的APIKey"
```

完整环境变量见下方"七、环境变量"。

### 第 4 步：启动前端

```bash
cd xwzx-news

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

浏览器访问 `http://localhost:5173` 即可使用。前端默认请求 `http://127.0.0.1:8000`（配置在 `src/config/api.js`）。

---

## 五、API 接口一览

所有接口返回统一格式：`{ "code": 200, "message": "xxx", "data": {...} }`

除注册、登录、新闻接口外，**其余接口均需携带鉴权头**：

```
Authorization: Bearer <token>
```

| 模块 | 方法 | 路径 | 说明 |
|------|------|------|------|
| 用户 | POST | `/api/user/register` | 注册 |
| 用户 | POST | `/api/user/login` | 登录（返回 token + 用户信息） |
| 用户 | GET | `/api/user/info` | 获取当前用户信息 🔒 |
| 用户 | PUT | `/api/user/update` | 修改个人信息 🔒 |
| 用户 | PUT | `/api/user/password` | 修改密码 🔒 |
| 新闻 | GET | `/api/news/categories` | 新闻分类列表 |
| 新闻 | GET | `/api/news/list` | 按分类分页获取新闻 |
| 新闻 | GET | `/api/news/detail?id=` | 新闻详情（浏览量+1、相关推荐） |
| 收藏 | GET | `/api/favorite/check?newsId=` | 检查收藏状态 🔒 |
| 收藏 | POST | `/api/favorite/add` | 添加收藏 🔒 |
| 收藏 | DELETE | `/api/favorite/remove?newsId=` | 取消收藏 🔒 |
| 收藏 | GET | `/api/favorite/list` | 收藏列表（分页） 🔒 |
| 收藏 | DELETE | `/api/favorite/clear` | 清空收藏 🔒 |
| 历史 | POST | `/api/history/add` | 记录浏览历史 🔒 |
| 历史 | GET | `/api/history/list` | 历史列表 🔒 |
| 历史 | DELETE | `/api/history/delete/{id}` | 删除单条历史 🔒 |
| 历史 | DELETE | `/api/history/clear` | 清空历史 🔒 |
| AI | POST | `/api/ai/chat` | AI 问答（SSE 流式） 🔒 |

> 🔒 = 需要登录（携带 token）。详细参数见 `toutiao_backend/API接口规范文档.md`。

---

## 六、核心设计

### 鉴权机制

本项目使用**数据库存储的随机 UUID 令牌**（非 JWT）：

1. 登录/注册成功后，后端生成 `uuid.uuid4()` 随机串作为 token，存入 `user_token` 表，有效期 **7 天**
2. 后续请求携带 `Authorization: Bearer <token>` 头
3. 每次请求后端**查库校验** token 是否存在且未过期，返回对应用户

**特点**：实现简单、可随时删除记录实现强制下线；缺点是有状态，每次请求需查库。

### 缓存策略

| 缓存 Key | 内容 | TTL |
|----------|------|-----|
| `news:categories` | 新闻分类 | 7200s（2小时） |
| `new_list:{category}:{page}:{size}` | 分类新闻列表 | 600s（10分钟） |

采用 **Cache-Aside（旁路缓存）**：先查缓存，未命中查库并回填；TTL 兜底自动过期。

### AI 问答

- 前端将对话历史 `messages` 数组传给后端
- 后端通过 `httpx` 异步调用 DeepSeek，以 **SSE（Server-Sent Events）流式**把回复逐字返回前端
- 流结束后把完整对话（messages + response）写入 `ai_chat` 表落库
- API Key 只保存在后端，**不暴露给前端**

### 响应统一格式

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {}
}
```

全局异常处理器会把各类错误统一转换为该格式（如数据库唯一约束冲突 → `"用户名已存在"`）。

---

## 七、环境变量

后端 `config/AI_config.py` 支持的环境变量：

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `DEEPSEEK_API_KEY` | 无 | **必填**，DeepSeek API Key |
| `DEEPSEEK_API_ENDPOINT` | `https://api.deepseek.com/v1/chat/completions` | API 地址 |
| `DEEPSEEK_MODEL` | `deepseek-v4-flash` | 模型名称 |
| `AI_REQUEST_TIMEOUT` | `120` | 请求超时（秒） |
| `AI_MAX_TOKENS` | `4096` | 最大 token 数 |
| `AI_TEMPERATURE` | `0.7` | 温度参数 |

数据库连接、Redis 连接目前为代码内配置（`config/DataBase_config.py`、`config/Redis_conf.py`），可按需修改。

---

## 八、常见问题

### 1. AI 问答返回 401 / 422

- **422**：前端请求缺少 `Authorization` 头（`AIChat.vue` 的 fetch 必须带 `Authorization: userStore.token`）
- **401**：token 无效或已过期（7 天），请重新登录
- **报错**：未配置 `DEEPSEEK_API_KEY`

### 2. Redis 缓存不生效 / 连接报错

`redis-py` 8.x 默认使用 RESP3 协议，会发送 `HELLO` 命令。如果 Redis 版本低于 **6.0**，会报：

```
unknown command `HELLO`
```

**解决**：升级 Redis 到 6.0+，或在 `config/Redis_conf.py` 的 `redis.Redis(...)` 中加 `protocol=2`：

```python
redis_client = redis.Redis(host='localhost', port=6379, db=0, protocol=2, decode_responses=True)
```

### 3. 数据库中文乱码

确保数据库、数据表均使用 `utf8mb4` 编码，连接串带上 `?charset=utf8mb4`。

### 4. 前端请求跨域

后端已配置 `CORSMiddleware`（允许所有来源），开发模式下无跨域问题。

### 5. AI 对话记录没有保存

- 流式过程中**客户端断开**不会保存（避免存半截对话）
- 检查 `ai_chat` 表是否存在，以及用户是否登录（需要 `user_id`）

---

## 九、开发计划 / 待办（建议）

- [ ] 后端新增 `requirements.txt`，统一管理依赖
- [ ] 前端 AI 问答页未登录跳转登录页拦截
- [ ] AI 问答历史记录查询接口
- [ ] 缓存写操作时的主动失效（数据变更时删除相关缓存）
- [ ] 管理员后台：新闻/分类的增删改查
