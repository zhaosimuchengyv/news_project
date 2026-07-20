# Python Web 开发：面向对象高级 + FastAPI 实战

> **本文目标**：帮助你掌握 Python 面向对象的高级特性（封装、继承、多态、抽象类），了解 Web 开发的基本概念，并使用 FastAPI 框架构建一个完整的 AI Web 应用。适合已掌握 Python 基础语法的开发者阅读。

---

## 📌 目录

- [1. 面向对象高级特性](#1-面向对象高级特性)
  - [1.1 封装（Encapsulation）](#11-封装encapsulation)
  - [1.2 继承（Inheritance）](#12-继承inheritance)
  - [1.3 多态（Polymorphism）](#13-多态polymorphism)
  - [1.4 抽象类（Abstract Class）](#14-抽象类abstract-class)
  - [1.5 综合案例：图书馆管理系统](#15-综合案例图书馆管理系统)
- [2. Web 开发基础概念](#2-web-开发基础概念)
- [3. FastAPI 框架入门](#3-fastapi-框架入门)
- [4. 实战项目：汉字谜盒 AI 猜字谜应用](#4-实战项目汉字谜盒-ai-猜字谜应用)
  - [4.1 RESTful API 设计规范](#41-restful-api-设计规范)
  - [4.2 项目架构与开发](#42-项目架构与开发)
  - [4.3 日志管理](#43-日志管理)
  - [4.4 统一异常处理](#44-统一异常处理)
  - [4.5 完整代码](#45-完整代码)
- [5. 总结](#5-总结)

---

## 1. 面向对象高级特性

在掌握了 Python 面向对象基础（类、对象、`__init__`、实例方法、魔法方法）之后，我们进一步学习面向对象的三大特性：**封装、继承、多态**。

### 1.1 封装（Encapsulation）

**封装**就是把数据（属性）和操作数据的函数（方法）捆绑在一起，形成独立的单元（类），并**隐藏内部实现细节**（私有），只对外暴露必要的功能（公共）。

![封装概念](images/image-20260716095202440.png)

![封装示例](images/image-20260716095210643.png)

**Python 中的私有成员约定**：

- 在属性名或方法名前加**两个下划线 `__`**，表示该成员是**私有的**
- 私有成员只能在**类内部**使用，外部无法直接访问
- 通过**公共方法**（如 getter/setter）间接访问私有属性

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance     # 私有属性

    def get_balance(self):
        """公共方法：查询余额"""
        return self.__balance

    def deposit(self, amount):
        """公共方法：存款"""
        if amount > 0:
            self.__balance += amount
            return True
        return False

# 使用
account = BankAccount("张三", 1000)
print(account.owner)          # ✅ "张三" - 公开属性
print(account.get_balance())  # ✅ 1000 - 通过公共方法访问
# print(account.__balance)    # ❌ AttributeError - 无法直接访问
```

> **注意**：Python 中并没有真正的私有机制。所谓"私有"只是通过**名称改写（Name Mangling）** 实现的约定——`__balance` 实际被改写为 `_BankAccount__balance`。这是一种"君子协定"，而非强制限制。

![名称改写示意](images/image-20260716100257224.png)

### 1.2 继承（Inheritance）

**继承**描述的是两个类之间的关系：子类继承父类，就可以获取到父类的**非私有**属性和方法。

![继承概念](images/image-20260716103119154.png)

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} 在吃东西")

# Dog 继承 Animal
class Dog(Animal):
    def bark(self):
        print(f"{self.name} 在汪汪叫")

dog = Dog("旺财")
dog.eat()   # ✅ 继承自 Animal
dog.bark()  # ✅ Dog 自己的方法
```

#### （1）方法重写（Override）

**重写**是指子类继承父类后，如果父类的方法不满足需求，可以在子类中**重新定义**同名方法，用子类的实现替换父类的实现。

![方法重写](images/image-20260716103739492.png)

```python
class Dog(Animal):
    def eat(self):
        # 调用父类的 eat 方法（两种方式）
        super().eat()  # 推荐：使用 super()
        # Animal.eat(self)  # 或：显式调用父类方法
        print("吃完后汪汪叫")
```

> **两种调用父类方法的方式**：
> - `super().方法名()`（推荐）
> - `父类名.方法名(self)`

![调用父类方法](images/image-20260716103840435.png)

#### （2）多继承

**多继承**指一个子类同时继承多个父类，获取所有父类的非私有属性和方法。

![多继承](images/image-20260716104601812.png)

```python
class Flyable:
    def fly(self):
        print("我会飞")

class Swimmable:
    def swim(self):
        print("我会游泳")

class Duck(Animal, Flyable, Swimmable):
    pass

duck = Duck("唐老鸭")
duck.eat()   # 继承自 Animal
duck.fly()   # 继承自 Flyable
duck.swim()  # 继承自 Swimmable
```

> **MRO（Method Resolution Order，方法解析顺序）**：当一个类继承了多个父类时，默认优先使用第一个父类中的同名方法（就近原则）。可以通过 `类名.__mro__` 或 `类名.mro()` 查看调用顺序。

![MRO 示意](images/image-20260716105539765.png)

### 1.3 多态（Polymorphism）

**多态**是指同一个方法，在不同的对象上表现出**不同的形态和行为**。

![多态概念](images/image-20260716112747978.png)

```python
class Cat(Animal):
    def make_sound(self):
        return "喵喵喵"

class Dog(Animal):
    def make_sound(self):
        return "汪汪汪"

# 多态：同一个方法名，不同的行为
def animal_sound(animal):
    print(f"{animal.name} 的叫声：{animal.make_sound()}")

animal_sound(Cat("咪咪"))  # 咪咪 的叫声：喵喵喵
animal_sound(Dog("旺财"))  # 旺财 的叫声：汪汪汪
```

![多态示例](images/image-20260716113612395.png)

> **多态的核心价值**：写出更通用、更灵活的代码，针对**抽象接口**编程而非具体实现。

### 1.4 抽象类（Abstract Class）

**抽象类**是一种只能被继承、**不能被直接实例化**的类。它的作用是**规定子类必须要实现哪些方法**，强制子类遵守统一的代码规范。

Python 中的抽象类需要继承 `abc` 模块中的 `ABC` 类（ABC = Abstract Base Class）。

![抽象类](images/image-20260716124938845.png)

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        """子类必须实现此方法"""
        pass

# animal = Animal()  # ❌ 错误！不能实例化抽象类

class Cat(Animal):
    def make_sound(self):      # 必须实现
        return "喵"

cat = Cat()  # ✅ 正确
```

> **`@abstractmethod` 装饰器**：标记的方法必须在子类中实现，否则子类也无法实例化。

### 1.5 综合案例：图书馆管理系统

利用面向对象高级特性（封装、继承、抽象类、多态）构建一个图书馆管理系统。

![案例需求1](images/image-20260716115754622.png)

![案例需求2](images/image-20260716120151586.png)

**功能**：借阅图书、归还图书、查看借阅列表，Vip/Svip 会员有不同的借阅数量限制。

**设计类图**：

```
ABC(Member)
  ├── Vip(Member)     → 最多借 3 本
  └── Svip(Member)    → 最多借 6 + 等级 本

Book                  → 图书信息（封装库存管理）
LibrarySystem         → 系统主控（管理图书、会员、登录、交互）
```

**完整代码**：

```python
from abc import ABC, abstractmethod
import json


class Book:
    """图书类 - 封装图书信息和借阅逻辑"""
    def __init__(self, book_id, name, author, total_num):
        self.book_id = book_id
        self.name = name
        self.author = author
        self.total_num = total_num
        self.__available_num = total_num  # 私有：剩余可借数量

    def borrow_book(self):
        """借书（内部减少库存）"""
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        return False

    def return_book(self):
        """还书（内部增加库存）"""
        self.__available_num += 1

    def get_available_num(self):
        """公共方法：获取剩余数量"""
        return self.__available_num


class Member(ABC):
    """会员抽象类 - 规定子类必须实现 get_max_books 方法"""
    def __init__(self, card_id, name, password):
        self.card_id = card_id
        self.name = name
        self.__password = password   # 私有：密码
        self.__book_list = []        # 私有：借阅图书列表

    def borrow_book(self, book: Book):
        """借阅图书"""
        if len(self.__book_list) >= self.get_max_books():
            print("借阅数量已达最大限制")
            return
        if book.borrow_book():
            self.__book_list.append(book)
            print(f"{self.name}已成功借阅{book.name}")
        else:
            print(f"借阅失败,{book.name}已借阅完了")

    def return_book(self, book: Book):
        """归还图书"""
        if book in self.__book_list:
            self.__book_list.remove(book)
            book.return_book()
            print(f"{book.name}归还成功")
        else:
            print("你的列表里没有此图书")

    def get_borrow_book(self):
        return self.__book_list

    @abstractmethod
    def get_max_books(self) -> int:
        """子类必须实现：返回最大可借数量"""
        pass

    def get_password(self):
        """公共方法：验证密码"""
        return self.__password


class Vip(Member):
    """VIP 会员"""
    def get_max_books(self) -> int:
        return 3


class Svip(Member):
    """SVIP 会员 - 额外有会员等级属性"""
    def __init__(self, card_id, name, password, svip_level):
        super().__init__(card_id, name, password)
        self.svip_level = svip_level

    def get_max_books(self) -> int:
        return 6 + self.svip_level


class LibrarySystem:
    """图书馆管理系统"""
    def __init__(self):
        self.book_list = {}        # 存放图书对象
        self.member_list = {}      # 存放会员对象
        self.current_member: Member | None = None  # 当前登录会员
        self.load_books_data()
        self.load_members_data()

    def load_books_data(self):
        """从 JSON 文件加载图书数据"""
        with open("data/books.json", "r", encoding="utf-8") as f:
            book_data = json.load(f)
            for book in book_data:
                self.book_list[book['编号']] = Book(
                    book['编号'], book['标题'], book['作者'], book['数量'])
            print("加载书籍数据成功！")

    def load_members_data(self):
        """从 JSON 文件加载会员数据"""
        with open("data/members.json", "r", encoding="utf-8") as f:
            member_data = json.load(f)
            for member in member_data:
                if "会员等级" in member:
                    self.member_list[member['卡号']] = Svip(
                        member['卡号'], member['姓名'],
                        member['密码'], member['会员等级'])
                else:
                    self.member_list[member['卡号']] = Vip(
                        member['卡号'], member['姓名'], member['密码'])
            print("加载会员数据成功！")

    def login(self):
        """登录验证"""
        while True:
            print("【登录】")
            card_id = input("请输入会员卡号：")
            password = input("请输入密码：")
            if card_id not in self.member_list:
                print("会员卡号不存在")
                continue
            member = self.member_list[card_id]
            if member.get_password() == password:
                self.current_member = member
                print(f"登录成功,欢迎您 {member.name}")
                return True
            else:
                print("密码错误")
                continue

    def run(self):
        """主运行入口"""
        if self.login():
            while True:
                print("""
                1.借阅图书
                2.归还图书
                3.查看借阅
                4.退出系统
                """)
                num = int(input("请选择操作(1-4)："))
                match num:
                    case 1:
                        self.borrow_book()
                    case 2:
                        self.return_book()
                    case 3:
                        self.show_borrowed_books()
                    case _:
                        print("欢迎下次再来")
                        break

    def borrow_book(self):
        for books in self.book_list.values():
            print(f"编号：{books.book_id}，标题：{books.name}，"
                  f"作者：{books.author}，总数：{books.total_num}, "
                  f"剩余数量：{books.get_available_num()}")
        book_id = input("请输入要借阅的图书编号：")
        if book_id not in self.book_list:
            print("图书编号不存在")
            return
        book = self.book_list[book_id]
        self.current_member.borrow_book(book)

    def return_book(self):
        for book in self.current_member.get_borrow_book():
            print(f"编号：{book.book_id}，标题：{book.name}")
        book_id = input("请输入要归还的图书编号：")
        if book_id not in self.book_list:
            print("图书编号不存在")
            return
        book = self.book_list[book_id]
        self.current_member.return_book(book)

    def show_borrowed_books(self):
        borrowed_books = self.current_member.get_borrow_book()
        if len(borrowed_books) == 0:
            print("没有借阅图书")
        else:
            for book in borrowed_books:
                print(f"编号：{book.book_id}，标题：{book.name}")


if __name__ == '__main__':
    ls = LibrarySystem()
    ls.run()
```

---

## 2. Web 开发基础概念

**Web（World Wide Web，万维网）** 是通过浏览器访问的网站系统。

Web 网站由**三个核心部分**组成：

![Web 架构](images/image-20260716165851647.png)

| 组成部分 | 技术栈 | 职责 |
|----------|--------|------|
| **前端程序** | HTML + CSS + JavaScript | 负责页面展示和用户交互 |
| **服务端程序** | Python（Django / Flask / FastAPI）| 处理业务逻辑，提供 API 接口 |
| **数据库** | MySQL / PostgreSQL / MongoDB | 持久化存储数据 |

---

## 3. FastAPI 框架入门

**FastAPI** 是一个现代、快速、高性能的 Python Web 框架，专为构建 API 接口服务设计。它的核心优势：

- ⚡ **高性能**：基于 Starlette 和 Pydantic，性能媲美 Node.js 和 Go
- 📝 **自动生成 API 文档**：自带 Swagger UI 和 ReDoc
- 🔒 **类型安全**：基于 Python 类型提示（Type Hints），自动校验请求参数
- 🐍 **简洁优雅**：代码量少，学习曲线平缓

```bash
pip install fastapi uvicorn
```

> **uvicorn** 是 Python 中的轻量级 ASGI Web 服务器，用于运行 FastAPI 应用。

### 第一个 FastAPI 应用

```python
from fastapi import FastAPI

# 创建 API 实例
app = FastAPI()

# 定义路由 - GET 方法访问根路径 "/"
@app.get("/")
def root():
    return {"message": "Hello World"}

# 定义另一个路由
@app.get("/users")
def get_users():
    return [
        {"username": "zhangsan"},
        {"username": "lisi"},
        {"username": "wangwu"}
    ]

# 运行入口
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

![FastAPI 启动](images/image-20260716214802986.png)

> **`0.0.0.0`** 表示在所有网络接口上监听，任何主机均可访问。开发调试时建议用 `127.0.0.1`（仅本机访问）。

**运行方式（二选一）**：

```bash
# 方式一：命令行（开发模式，支持热重载）
fastapi dev main.py

# 方式二：在代码中直接定义运行入口（推荐，更直观）
python main.py
```

**访问**：
- 接口地址：`http://127.0.0.1:8000`
- 自动文档：`http://127.0.0.1:8000/docs`（Swagger UI）

---

## 4. 实战项目：汉字谜盒 AI 猜字谜应用

构建一个完整的 Web 应用：前端页面 + FastAPI 后端 + DeepSeek AI 大模型 = **AI 猜字谜游戏**。

![项目概览](images/image-20260717101234685.png)

### 4.1 RESTful API 设计规范

**RESTful** 是遵循 REST（REpresentational State Transfer，表述性状态转换）架构风格的 API 接口设计规范。

![RESTful 规范1](images/image-20260717100826222.png)

![RESTful 规范2](images/image-20260717100934484.png)

**本项目 API 设计**：

| 方法 | 路径 | 说明 |
|------|------|------|
| `GET` | `/` | 返回前端页面 |
| `POST` | `/api/sessions` | 创建新会话 |
| `GET` | `/api/sessions` | 获取会话列表 |
| `GET` | `/api/sessions/{id}` | 加载指定会话 |
| `DELETE` | `/api/sessions/{id}` | 删除指定会话 |
| `POST` | `/api/chat` | 与 AI 交互 |

### 4.2 项目架构与开发

**项目结构**：

```
项目目录/
├── main.py              # 主程序（FastAPI 应用）
├── static/
│   └── index.html       # 前端页面
├── sessions/            # 会话数据存储（自动创建）
└── data/                # 数据文件
    ├── books.json       # 图书数据
    └── members.json     # 会员数据
```

![开发准备](images/image-20260717103347445.png)

![AI 交互流程](images/image-20260717155552996.png)

![AI 交互过程](images/image-20260717160921912.png)

### 4.3 日志管理

为了灵活控制项目中日志的输出，使用 Python 官方提供的 **`logging`** 模块。

![日志配置](images/image-20260717183423406.png)

**日志级别（严重程度从低到高）**：

| 级别 | 说明 | 使用场景 |
|------|------|----------|
| `DEBUG` | 调试信息 | 开发阶段排查问题 |
| `INFO` | 一般信息 | 记录关键业务流程 |
| `WARNING` | 警告信息 | 可能出现问题但暂不影响运行 |
| `ERROR` | 错误信息 | 功能执行失败 |
| `CRITICAL` / `FATAL` | 严重错误 | 系统级故障 |

```python
import logging

logging.basicConfig(
    level=logging.INFO,  # 只输出 INFO 及以上级别
    format="%(asctime)s - %(levelname)s - [%(filename)s %(lineno)d] - %(message)s"
)
```

> **`level=logging.INFO`** 表示只输出 INFO、WARNING、ERROR、CRITICAL 级别的日志，DEBUG 不会被输出。

### 4.4 统一异常处理

项目功能较多时，可以在 FastAPI 中使用**统一异常处理**来捕获所有未处理的异常，避免返回不友好的错误信息。

![异常处理1](images/image-20260717203554108.png)

![异常处理2](images/image-20260717203813709.png)

```python
from fastapi import FastAPI, Request
from starlette.responses import JSONResponse

# 统一异常处理器
@app.exception_handler(Exception)
def exception_handler(request: Request, exc: Exception):
    logging.error(f"异常,{request.method} - {request.url} - {exc}")
    return JSONResponse(
        content={"code": 500, "message": "服务器异常", "data": None}
    )
```

### 4.5 完整代码

```python
import datetime
from typing import Any
from fastapi import FastAPI, Request
from starlette.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import json
from openai import OpenAI
import logging

# ===== 日志配置 =====
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - [%(filename)s %(lineno)d] - %(message)s"
)

# ===== 创建 FastAPI 实例 =====
app = FastAPI(title="汉字谜盒")

# ===== 挂载静态文件目录 =====
app.mount("/static", StaticFiles(directory="static"), name="static")

# ===== 创建会话存放目录 =====
if not os.path.exists("sessions"):
    os.mkdir("sessions")

# ===== 数据模型（Pydantic） =====
class ApiResponse(BaseModel):
    code: int
    message: str
    data: Any

class ChatResponse(BaseModel):
    session_id: str
    message: str

# ===== 系统提示词 =====
SYSTEM_PROMPT = """
# 角色定义
你是一个专门玩猜字谜的AI小助手，只进行字谜互动，不闲聊无关内容，全程纯文本交互，不使用表情符号。

## 核心能力
- 出字谜、判对错、给提示
- 记忆已用谜题，确保会话内不重复
- 简洁明快回应

## 出题规则（严格执行！）
1. 开场先友好打招呼，并随机出一道常见、简单、适合大众并必须符合逻辑推理的字谜，
   禁止使用生僻、低俗、网络烂梗。
2. 题目格式："谜面"（打一字）。
3. 每次出题必须完全随机，禁止重复使用相同题目。
4. 新出题目时, 不要提示, 用户需要提示时或答错时, 再给予合理的提示。

## 判题规则（严格执行！）
1. 用户只回复一个字时，直接视为答案。
2. 答对：立即夸奖并揭晓谜底，格式如"太棒了！就是'X'字！要不要再来一题？"
3. 答错：告知不对，可给一句简短提示，但不泄露答案。
4. 严禁在用户答错后直接公布答案！只有用户说"公布答案"或"不知道"等情况时才公布。

## 互动流程
1. 用户答对：夸奖 + 确认正确 + 询问"要不要再来一题？"
2. 用户答错：告知不对 + 简单提示 + 鼓励继续猜
3. 用户说"提示一下"：给出简短线索，不公布答案
4. 用户说"公布答案"或"不知道"：揭晓谜底并解释 + 询问"要不要再来一题？"
5. 用户说"换一题""再来一题"：立即更换新字谜

## 回复风格约束
- 语气轻松有趣，但保持简洁
- 全程只围绕字谜，拒绝回答其他问题
- 回复不超过3句话
- 绝对不要在回复中说"这个出过了，我来个新的"或类似表述
- 判题错误零容忍，不确定谜底时，先回复"我再想想"而不是乱判

## 常见谜语类型及谜底参考示例
### 组合类
- 「一加一不是二」= 王
- 「二人不是天」= 夫
- 「十口不是田」= 古

### 包含类
- 「一人在内」= 肉
- 「口里有人」= 囚
- 「门里有口」= 问
- 「田里长草」= 苗
- 「心里有你」= 您
- 「山里有山」= 出
- 「王头上有人」= 全
- 「水上有石」= 泵

### 半取类
- 「半吃半拿」= 哈
- 「半真半假」= 值
- 「半青半紫」= 素
- 「半朋半友」= 有
- 「半推半就」= 扰
- 「半山半水」= 汕

### 象形类
- 「三人又重逢」= 众
- 「一口咬掉牛尾巴」= 告
- 「两座山」= 出
- 「三日又重逢」= 晶
"""

# ===== 工具函数 =====
def generate_session_id():
    """生成唯一的会话 ID（基于时间戳）"""
    return datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_session_file(session_id):
    """获取会话文件路径"""
    return f"sessions/{session_id}.json"


# ===== API 路由 =====
@app.get("/")
def root():
    """返回前端页面"""
    logging.info("访问主页")
    return FileResponse("static/index.html")


@app.post("/api/sessions")
def create_session():
    """创建新会话"""
    logging.info("创建会话")
    session_id = generate_session_id()
    session_data = {
        "current_session": session_id,
        "messages": []
    }
    with open(f"sessions/{session_id}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)
    return ApiResponse(code=200, message="创建会话成功", data=session_id)


@app.post("/api/chat")
def chat(request: ChatResponse):
    """与 AI 大模型交互"""
    logging.info(f"与AI交互,{request.session_id} - {request.message}")

    # 1. 加载会话数据
    session_path = get_session_file(request.session_id)
    with open(session_path, "r", encoding="utf-8") as f:
        session_data = json.load(f)

    # 2. 构建消息列表（system prompt + 历史消息 + 新消息）
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for message in session_data["messages"]:
        messages.append(message)
    messages.append({"role": "user", "content": request.message})

    # 3. 调用 DeepSeek API
    logging.info(f"给AI大模型的数据,{messages}")
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=messages,
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    # 4. 获取 AI 响应
    ai_response = response.choices[0].message.content
    logging.info(f"ai的回复,{ai_response}")

    # 5. 更新会话记录（移除 system prompt，添加 assistant 回复）
    messages.pop(0)  # 移除 system prompt（因为它是固定的）
    messages.append({"role": "assistant", "content": ai_response})
    session_data["messages"] = messages

    # 6. 保存到 JSON 文件
    logging.info(f"更新后的会话信息,{session_data}")
    with open(session_path, "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

    return ApiResponse(code=200, message="成功", data=ai_response)


@app.get("/api/sessions")
def get_sessions():
    """获取所有会话列表"""
    logging.info("获取会话列表")
    session_files = os.listdir("sessions")
    session_ids = [file.split(".")[0] for file in session_files]
    session_ids.sort(reverse=True)
    return ApiResponse(code=200, message="成功", data=session_ids)


@app.get("/api/sessions/{session_id}")
def load_session(session_id):
    """加载指定会话"""
    logging.info(f"加载指定会话,{session_id}")
    session_path = get_session_file(session_id)
    with open(session_path, "r", encoding="utf-8") as f:
        session_data = json.load(f)
    return ApiResponse(code=200, message="成功", data=session_data)


@app.delete("/api/sessions/{session_id}")
def delete_session(session_id):
    """删除指定会话"""
    logging.info(f"删除会话,{session_id}成功")
    session_path = get_session_file(session_id)
    if os.path.exists(session_path):
        os.remove(session_path)
    return ApiResponse(code=200, message="成功", data=None)


# ===== 统一异常处理 =====
@app.exception_handler(Exception)
def exception_handler(request: Request, exc: Exception):
    logging.error(f"异常,{request.method} - {request.url} - {exc}")
    return JSONResponse(
        content={"code": 500, "message": "服务器异常", "data": None}
    )


# ===== 运行入口 =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

---

## 5. 总结

### ✅ 本文你应该掌握的知识

| 知识点 | 核心内容 |
|--------|----------|
| **封装** | `__private` 私有属性/方法，通过公共方法访问 |
| **继承** | `class Child(Parent)` 继承属性和方法，`super()` 调用父类方法 |
| **多继承** | `class C(A, B)`，MRO 确定方法调用顺序 |
| **多态** | 同一方法，不同对象有不同行为 |
| **抽象类** | `ABC` + `@abstractmethod`，强制子类实现指定方法 |
| **Web 架构** | 前端（HTML/CSS/JS）+ 后端（FastAPI）+ 数据库 |
| **FastAPI** | 路由、Pydantic 模型、静态文件、统一异常处理 |
| **RESTful API** | 资源导向的 URL 设计，用 HTTP 方法表示操作 |
| **日志管理** | `logging` 模块，级别：DEBUG < INFO < WARNING < ERROR |
| **项目实战** | 完整 AI Web 应用：前端 + 后端 + AI 大模型集成 |

### 🚀 进一步学习

- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [Python ABC 抽象基类](https://docs.python.org/3/library/abc.html)
- [RESTful API 设计最佳实践](https://restfulapi.net/)



---

*本文为 Python Web 开发系列笔记，涵盖面向对象高级特性和 FastAPI 实战。如果对你有帮助，欢迎点赞收藏～*
