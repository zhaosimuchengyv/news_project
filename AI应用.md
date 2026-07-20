# AI 应用开发入门：从大模型调用到 Web 应用搭建

> **本文目标**：帮助你理解 AI 大模型的基本概念，学会通过 API 调用大模型，掌握提示词工程的基础技巧，并使用 Streamlit 快速构建 AI 应用。适合有一定 Python 基础的开发者阅读。

---

## 📌 目录

- [1. 概述：AI、大模型与 AI 应用](#1-概述ai大模型与-ai-应用)
- [2. AI 应用基础知识](#2-ai-应用基础知识)
  - [2.1 大模型部署方式](#21-大模型部署方式)
  - [2.2 大模型调用](#22-大模型调用)
  - [2.3 提示词工程（Prompt Engineering）](#23-提示词工程prompt-engineering)
  - [2.4 Streamlit 快速构建 Web 应用](#24-streamlit-快速构建-web-应用)
  - [2.5 文件操作基础](#25-文件操作基础)
- [3. 实战项目：AI 智能伴侣](#3-实战项目ai-智能伴侣)
- [4. 总结](#4-总结)

---

## 1. 概述：AI、大模型与 AI 应用

在深入技术细节之前，我们先理清三个核心概念：

| 概念 | 定义 | 通俗理解 |
|------|------|----------|
| **AI（人工智能）** | Artificial Intelligence，一个学科领域的统称 | 让机器像人一样思考和解决问题的**目标** |
| **AI 大模型（LLM）** | 大语言模型，参数量达数十亿至数千亿的神经网络程序 | 实现 AI 的**具体技术手段** |
| **AI 应用** | 将大模型技术落地到具体业务场景的产品或服务 | 大模型技术的**实际用途** |

> **一句话总结**：AI 是目标，大模型是手段，AI 应用是落地。

---

## 2. AI 应用基础知识

### 2.1 大模型部署方式

#### 2.1.1 什么是 API？

**API（Application Programming Interface，应用程序编程接口）** 是软件之间的标准化"桥梁"，允许开发者无需了解内部细节即可调用外部功能或数据。

![API 调用示意图](images/image-20260703152648608.png)

> **💡 对于大多数开发者来说，通过 API 调用大模型是最实用、最快捷的方式。**

#### 2.1.2 方式一：Ollama 本地部署

**Ollama** 是一个在本地运行、管理大语言模型的工具。适合对数据隐私要求高、或需要离线使用的场景。

- 官网：[https://ollama.com/](https://ollama.com/)
- 根据电脑配置选择适合的模型（如 `llama3`、`qwen2`、`deepseek-r1` 等）
- 优点：免费、数据不出本地
- 缺点：受限于本地硬件性能

#### 2.1.3 方式二：官方开放 API（推荐入门）

通过云服务商提供的 API 接口调用大模型，是目前最主流的方式。

![官方 API 调用示意](images/image-20260705093230256.png)

**主流 API 服务商对比**：

| 服务商 | 特点 | 适合场景 |
|--------|------|----------|
| **DeepSeek** | 国产模型，性价比极高，代码能力强 | 日常开发、编程辅助 |
| **OpenAI** | GPT 系列，生态完善 | 通用对话、复杂推理 |
| **通义千问** | 阿里云出品，中文能力强 | 中文场景、企业应用 |
| **文心一言** | 百度出品 | 中文内容生成 |

---

### 2.2 大模型调用

#### 2.2.1 网络基础知识

在调用 API 之前，需要了解几个基本的网络概念：

**（1）IP 地址**

IP 地址是设备在互联网中的"唯一身份证"，用来定位设备在网络中的位置。

- **IPv4**：32 位二进制地址，如 `192.168.1.1`
- **IPv6**：128 位二进制地址，用于解决 IPv4 地址枯竭问题

![IP地址示意](images/image-20260705094225545.png)

> **特别注意**：`127.0.0.1` 是一个非常特殊的 IP 地址，表示**本机地址**（也称为本地回环地址），常用于本地开发调试。

**（2）域名（Domain Name）**

IP 地址不便于记忆，因此设计了域名系统。通过 **DNS（域名解析服务器）** 将域名和 IP 地址相互映射。

例如：`localhost` 就是本机域名，等价于 `127.0.0.1`。

![域名解析示意](images/image-20260705094458157.png)

**（3）端口号（Port）**

端口号是整数，取值范围 `0-65535`，用于标识计算机中**正在运行的程序**。

![端口号示意](images/image-20260705094637294.png)

**常用默认端口**：

| 协议 | 默认端口 |
|------|----------|
| HTTP | 80 |
| HTTPS | 443 |

#### 2.2.2 HTTP 协议

**（1）网络模型**

互联网连接了数以亿计的设备，国际 ISO 组织统一了网络通信的标准模型：

- **OSI 网络模型**：全球网络互连标准模型（7 层）
- **TCP/IP 网络模型**：OSI 的简化版（4 层），实际应用最广泛

![网络模型示意](images/image-20260705095339696.png)

> **作为应用开发者，我们只需要关注应用层的 HTTP 协议即可。**

**（2）HTTP 协议详解**

**HTTP（Hyper Text Transfer Protocol，超文本传输协议）** 规定了客户端和服务器之间数据传输的规则。

![HTTP 协议示意](images/image-20260705101250624.png)

**HTTP 的三大特点**：

| 特点 | 说明 |
|------|------|
| **基于文本** | 请求和响应内容为文本格式，底层通过 TCP 协议传输，稳定性强 |
| **请求-响应模型** | 一次请求对应一次响应，必须由客户端先发起请求 |
| **无状态** | 服务端不会记忆与客户端的历史交互信息，每次请求都是独立的 |

**HTTP 请求数据格式**：

![HTTP 请求格式](images/image-20260705102105745.png)

![HTTP 请求格式详解](images/image-20260705102127705.png)

请求主要包含：
- **请求行**：请求方法（GET/POST 等）、URL、HTTP 版本
- **请求头（Headers）**：附加信息，如认证 Token、内容类型等
- **请求体（Body）**：发送给服务器的数据（GET 请求通常没有 Body）

**HTTP 响应数据格式**：

![HTTP 响应格式](images/image-20260705104441732.png)

响应主要包含：
- **状态行**：HTTP 版本、状态码（如 200 成功、404 未找到）
- **响应头（Headers）**：响应元数据
- **响应体（Body）**：服务器返回的实际数据

#### 2.2.3 Apifox 接口测试

**Apifox** 是一款 API 设计、开发、测试的一体化协作平台，是项目开发中进行 API 接口调试的神器。

在实际编码之前，建议先用 Apifox（或 Postman）测试 API 接口，确认接口可用后再写代码。

**（1）JSON 格式介绍**

API 交互中最常用的数据格式是 **JSON（JavaScript Object Notation）**。

JSON 的表现形式类似于 Python 中的字典，都是 `key: value` 的形式，但 **所有 key 必须使用双引号**。

![JSON 格式示意](images/image-20260705113058323.png)

**JSON 支持的数据类型**：

| 类型 | 示例 |
|------|------|
| 字符串 | `"hello"` |
| 数字 | `42`, `3.14` |
| 布尔值 | `true`, `false` |
| 空值 | `null` |
| 数组 | `[1, 2, 3]` |
| 对象 | `{"key": "value"}` |

**（2）会话记忆的实现原理**

与 AI 大模型的交互本质是**无状态的**，每次请求响应都是相互独立的——AI 大模型本身没有真正的"记忆"能力。

![无状态示意](images/image-20260705115007911.png)

**那么 ChatGPT、DeepSeek 等应用是如何实现"记住"对话的呢？**

最基本的方法是**"会话历史滚雪球"**策略：

![会话历史策略1](images/image-20260705115326103.png)

![会话历史策略2](images/image-20260705142819893.png)

> **核心原理**：将历史对话记录拼接在每次请求的 messages 中，给大模型造成"我记得之前的对话"的假象。

#### 2.2.4 Python 代码调用大模型

在 Python 中调用大模型 API，通常需要以下步骤：

**（1）安装依赖**

```bash
pip install openai
```

> **说明**：`openai` 是 OpenAI 官方提供的 Python SDK。由于 DeepSeek 等许多国产大模型兼容 OpenAI 的 API 格式，因此可以使用同一个 SDK 调用不同模型，只需修改 `base_url` 即可。

**（2）PyPI 与 pip**

- **PyPI（Python Package Index）**：Python 官方和社区共同维护的第三方软件包仓库
- **pip**：Python 官方提供的包管理工具，支持包的查找、下载、安装、卸载

**（3）完整调用示例**

```python
# 请先安装 OpenAI SDK: pip3 install openai
import os
from openai import OpenAI

# 创建客户端
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),  # 从环境变量读取 API Key
    base_url="https://api.deepseek.com"            # API 地址
)

# 发起请求
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello，你是什么模型"},
    ],
    stream=False,                                  # 非流式输出
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}}
)

# 打印回复
print(response.choices[0].message.content)
```

![代码调用示意](images/image-20260705160323747.png)

**关键参数说明**：

| 参数 | 说明 |
|------|------|
| `model` | 使用的模型名称 |
| `messages` | 对话消息列表，包含 system（系统指令）和 user（用户消息）两种角色 |
| `stream` | `False` 为一次性返回，`True` 为流式逐字返回（适合聊天场景） |
| `api_key` | API 密钥，**务必通过环境变量管理，不要硬编码在代码中** |

> **🔐 安全建议**：永远不要把 API Key 直接写在代码里！推荐使用环境变量：
> ```bash
> export DEEPSEEK_API_KEY="your-api-key-here"
> ```

---

### 2.3 提示词工程（Prompt Engineering）

**提示词（Prompt）** 是引导大模型进行内容生成的输入（一句话、一个问题等）。

**提示词工程（Prompt Engineering）** 就是通过有技巧地编写提示词，使大模型生成尽可能符合预期的内容。这一持续优化的过程被称为提示词工程。

![提示词工程示意1](images/image-20260705161030291.png)

![提示词工程示意2](images/image-20260705161044468.png)

#### 编写高质量提示词的技巧

| 技巧 | 说明 | 示例 |
|------|------|------|
| **明确角色** | 告诉模型它扮演什么角色 | "你是一个资深 Python 工程师" |
| **给出规则** | 明确约束条件 | "回复不超过 3 句话，不要使用表情符号" |
| **提供示例（Few-shot）** | 给出期望的输出示例 | 提供几个问答样例 |
| **结构化输出** | 要求特定格式 | "请以 JSON 格式返回" |
| **分步骤** | 复杂任务拆解为步骤 | "首先...然后...最后..." |

---

### 2.4 Streamlit 快速构建 Web 应用

**Streamlit** 是一个开源的 Python 库，专为数据工程师及机器学习工程师设计，可以**只用 Python 代码**快速构建交互式 Web 应用，**无需掌握 HTML/CSS/JavaScript 等前端技术**。

```bash
pip install streamlit
```

![Streamlit 示意](images/image-20260711103232850.png)

> **📖 更多用法请参考 Streamlit 官方文档：[https://docs.streamlit.io/](https://docs.streamlit.io/)**

#### Streamlit 常用组件速查

| 功能 | 代码 | 说明 |
|------|------|------|
| 标题 | `st.title("标题")` | 页面大标题 |
| 文本 | `st.text("文本")` | 普通文本 |
| 输入框 | `st.text_input("标签")` | 单行文本输入 |
| 文本域 | `st.text_area("标签")` | 多行文本输入 |
| 聊天输入 | `st.chat_input("提示")` | 聊天消息输入框 |
| 聊天消息 | `st.chat_message("user").write(msg)` | 显示聊天消息 |
| 侧边栏 | `st.sidebar` | 侧边栏容器 |
| 按钮 | `st.button("标签")` | 可点击按钮 |
| 状态管理 | `st.session_state` | 跨界面状态持久化 |

---

### 2.5 文件操作基础

在进行 AI 应用开发时，文件的读写操作是必不可少的技能（如保存对话记录、读取数据文件等）。

#### 2.5.1 文件操作三步走

日常操作文件分为三步：**打开 → 读/写 → 关闭**。

#### 2.5.2 文件路径

| 类型 | 说明 | 示例 |
|------|------|------|
| **相对路径** | 相对于当前文件的位置 | `./resources/data.txt`（`./` 可省略） |
| `..` | 上一级目录 | `../data/file.txt` |
| **绝对路径** | 从盘符开始的完整路径 | `D:/project/data/file.txt` |

#### 2.5.3 操作模式

| 模式 | 说明 |
|------|------|
| `r` | **只读**模式，文件指针在开头（默认模式） |
| `w` | **只写**模式，从头覆盖写入；文件不存在则创建 |
| `a` | **追加**模式，在文件末尾追加内容；文件不存在则创建 |

![文件操作示意](images/image-20260712091319087.png)

#### 2.5.4 编码（Encoding）

编码是将字符（文字、数字、符号）转换为计算机能够存储和处理的数字代码的规则系统。

常见编码：**ASCII**、**GBK**、**UTF-8**（推荐，兼容性最好）。

> **注意**：如果操作完文件没有调用 `close()` 方法关闭，同时程序没有停止运行，那么这个文件将一直被 Python 程序占用，其他程序无法操作。

![文件关闭示意](images/image-20260712101013105.png)

#### 2.5.5 推荐写法：with 语句

推荐将 `f.close()` 放在 `finally` 中确保文件一定被关闭，但更推荐使用 **`with` 语句（上下文管理器）**：

![with 语句示意](images/image-20260712102623757.png)

> **`with` 语句的核心作用**：确保资源总是被正确获取和释放。即使发生异常，也会被正确释放。这是项目开发中的推荐方式。

`with` 语句会在代码块结束后**自动关闭文件**（即自动执行 `f.close()` 操作）。

![with 自动关闭](images/image-20260712102957665.png)

#### 2.5.6 JSON 文件操作

![JSON 操作示意](images/image-20260712103157886.png)

**常用参数**：

| 参数 | 说明 |
|------|------|
| `ensure_ascii=False` | 非 ASCII 字符（如中文）保留原样输出，不做转义 |
| `indent=2` | 输出的 JSON 数据添加缩进，便于阅读（格式化） |

```python
import json

# 写入 JSON
data = {"name": "小王", "age": 18}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 读取 JSON
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)
```

---

## 3. 实战项目：AI 智能伴侣

将前面所学的知识整合起来，构建一个基于 Streamlit + DeepSeek API 的 **AI 智能伴侣** Web 应用。

### 项目功能

- 🤖 基于大模型的 AI 对话
- 💬 自定义伴侣昵称和性格
- 📝 多会话管理（新建/切换/删除会话）
- 💾 自动保存会话记录到本地 JSON 文件
- 🔄 流式输出（打字机效果）
- 🎛️ 侧边栏控制面板

### 完整代码

```python
import streamlit as st
import os
from openai import OpenAI
import datetime
import json

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

def save_session():
    """保存当前会话记录到 JSON 文件"""
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "name": st.session_state.name,
            "character": st.session_state.character,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }
        # 如果 sessions 目录不存在，则创建
        if not os.path.exists("sessions"):
            os.mkdir("sessions")
        # 保存会话数据
        with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

def load_sessions():
    """加载所有历史会话列表"""
    session_list = []
    if os.path.exists("sessions"):
        for file in os.listdir("sessions"):
            if file.endswith(".json"):
                session_list.append(file[:-5])  # 去掉 .json 后缀
        session_list.sort(reverse=True)
    return session_list

def load_session(session_name):
    """加载指定会话的数据"""
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.name = session_data["name"]
                st.session_state.character = session_data["character"]
                st.session_state.current_session = session_data["current_session"]
                st.session_state.messages = session_data["messages"]
    except Exception as e:
        st.error("加载会话失败")

def delete_session(session_name):
    """删除指定会话"""
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            # 如果删除的是当前会话，则需要重置消息列表
            if st.session_state.current_session == session_name:
                st.session_state.messages = []
                st.session_state.current_session = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    except Exception as e:
        st.error("删除会话失败")

# ===== 初始化会话状态 =====
if "messages" not in st.session_state:
    st.session_state.messages = []
if "name" not in st.session_state:
    st.session_state.name = "小可爱"
if "character" not in st.session_state:
    st.session_state.character = "活泼开朗的浙江女孩"
if "current_session" not in st.session_state:
    st.session_state.current_session = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

st.title("AI智能伴侣")
st.text(f"当前会话名称：{st.session_state.current_session}")

# ===== 展示聊天记录 =====
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# ===== 系统提示词 =====
system_prompt = """
        你叫 %s，现在是用户的真实伴侣，请完全代入伴侣角色。
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容, 要充分体现伴侣的性格特征
        伴侣性格：
            - %s
        你必须严格遵守上述规则来回复用户。
    """

# ===== 侧边栏 - 控制面板 =====
with st.sidebar:
    st.subheader("AI控制面板")
    if st.button("重置会话", width="stretch", icon="✏️"):
        save_session()
        if st.session_state.messages:
            # 重置会话
            st.session_state.messages = []
            st.session_state.current_session = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            save_session()
            st.rerun()

    st.text("会话历史")
    session_list = load_sessions()
    for i in session_list:
        col1, col2 = st.columns([4, 1])
        with col1:
            # 三元条件判断：当前会话高亮显示
            if st.button(i, width="stretch",
                         type="primary" if i == st.session_state.current_session else "secondary"):
                load_session(i)
                st.rerun()
        with col2:
            if st.button("", width="stretch", icon="❌", key=f"del_{i}"):
                delete_session(i)
                st.rerun()

    st.divider()
    st.subheader("AI智能伴侣信息")
    name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.name)
    if name:
        st.session_state.name = name
    description = st.text_area("性格", placeholder="请输入伴侣性格", value=st.session_state.character)
    if description:
        st.session_state.character = description

# ===== 消息输入与 AI 回复 =====
msg = st.chat_input("请输入你的问题：")
if msg:
    st.chat_message("user").write(msg)
    print("调用AI大模型，用户输入消息：", msg)

    # 保存用户消息
    st.session_state.messages.append({"role": "user", "content": msg})

    # 调用 AI 大模型
    print([{"role": "system", "content": system_prompt % (st.session_state.name, st.session_state.character)},
            *st.session_state.messages])

    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")

    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.name, st.session_state.character)},
            *st.session_state.messages,
        ],
        stream=True,                   # 流式输出
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    # 流式输出（打字机效果）
    response_message = st.empty()
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})

    # 保存会话数据
    save_session()
```

### 运行方式

```bash
streamlit run app.py
```

### 项目架构说明

```
项目目录/
├── app.py              # 主程序
├── sessions/           # 会话存储目录（自动创建）
│   ├── 2026-07-15_10-30-00.json
│   └── 2026-07-15_11-00-00.json
└── requirements.txt    # 依赖列表
```

**依赖项** (`requirements.txt`)：

```
streamlit
openai
```

---

## 4. 总结

### ✅ 本文你应该掌握的知识

| 知识点 | 核心内容 |
|--------|----------|
| **AI 基本概念** | AI / LLM / AI 应用的区别与联系 |
| **API 调用原理** | IP、域名、端口、HTTP 协议 |
| **Python 调用大模型** | 使用 `openai` SDK，兼容多家模型厂商 |
| **提示词工程** | 角色设定、规则约束、结构化输出 |
| **Streamlit** | 纯 Python 构建 Web 应用 |
| **文件操作** | 路径、模式、编码、with 语句、JSON 处理 |
| **会话管理** | 无状态 API + 历史消息拼接 = "假记忆" |

### 🚀 进一步学习

- [Streamlit 官方文档](https://docs.streamlit.io/)
- [DeepSeek API 文档](https://platform.deepseek.com/api-docs/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)



---

*本文为 Python + AI 应用开发系列笔记，适合有一定 Python 基础的开发者。如果对你有帮助，欢迎点赞收藏～*
