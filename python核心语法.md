# Python 核心语法完全指南

> **本文目标**：系统全面地讲解 Python 核心语法，从变量、数据类型、流程控制到函数、模块、面向对象编程和异常处理。适合零基础入门学习者和需要系统复习的开发者。

---

## 📌 目录

- [1. 数据存储与运算](#1-数据存储与运算)
  - [1.1 字面量与变量](#11-字面量与变量)
  - [1.2 标识符命名规则](#12-标识符命名规则)
  - [1.3 数据类型](#13-数据类型)
  - [1.4 字符串](#14-字符串)
  - [1.5 输入与输出](#15-输入与输出)
  - [1.6 运算符](#16-运算符)
- [2. 流程控制语句](#2-流程控制语句)
  - [2.1 if 条件判断](#21-if-条件判断)
  - [2.2 match...case 模式匹配](#22-matchcase-模式匹配)
  - [2.3 while 循环](#23-while-循环)
  - [2.4 for 循环](#24-for-循环)
  - [2.5 嵌套循环](#25-嵌套循环)
  - [2.6 break 与 continue](#26-break-与-continue)
- [3. 数据存储容器](#3-数据存储容器)
  - [3.1 列表（list）](#31-列表list)
  - [3.2 字符串（str）](#32-字符串str)
  - [3.3 元组（tuple）](#33-元组tuple)
  - [3.4 集合（set）](#34-集合set)
  - [3.5 字典（dict）](#35-字典dict)
  - [3.6 容器总结对比](#36-容器总结对比)
- [4. 函数](#4-函数)
  - [4.1 函数的定义与调用](#41-函数的定义与调用)
  - [4.2 函数的说明文档（Docstring）](#42-函数的说明文档docstring)
  - [4.3 变量的作用域（global）](#43-变量的作用域global)
  - [4.4 函数参数详解](#44-函数参数详解)
  - [4.5 匿名函数（lambda）](#45-匿名函数lambda)
  - [4.6 类型注解（Type Hints）](#46-类型注解type-hints)
- [5. 模块与包](#5-模块与包)
  - [5.1 自定义模块](#51-自定义模块)
  - [5.2 包（package）](#52-包package)
- [6. 面向对象基础](#6-面向对象基础)
  - [6.1 类与对象](#61-类与对象)
  - [6.2 类的定义与实例化](#62-类的定义与实例化)
  - [6.3 实例方法](#63-实例方法)
  - [6.4 魔法方法](#64-魔法方法)
  - [6.5 实例属性与类属性](#65-实例属性与类属性)
  - [6.6 综合案例：教务管理系统](#66-综合案例教务管理系统)
- [7. 异常处理](#7-异常处理)
- [8. 总结](#8-总结)

---

## 1. 数据存储与运算

### 1.1 字面量与变量

#### （1）字面量（Literal）

字面量是程序中**直接书写的固定值**。

**常见字面量类型**：

![字面量类型](images/image-20260616144947415.png)

| 类型 | 示例 | 说明 |
|------|------|------|
| 整数（int） | `42`, `-10`, `0` | 没有小数点的数字 |
| 浮点数（float） | `3.14`, `-0.5`, `1.0` | 带小数点的数字 |
| 字符串（str） | `"Hello"`, `'Python'` | 用引号包裹的文本 |
| 布尔值（bool） | `True`, `False` | 只有两个取值 |
| 空值（NoneType） | `None` | 表示"没有值" |

> **特别注意**：布尔类型本质就是数字类型。在涉及数学运算时，`True` 自动转为 `1`，`False` 自动转为 `0`。
>
> ```python
> print(True + 1)   # 2
> print(False + 1)  # 1
> ```

#### （2）变量（Variable）

变量是程序中用来**存储单个数据的容器**，通常把经常发生变化的数据存储在变量中。

```python
# 定义变量：变量名 = 变量的值
num = 1141.1
print(num)

# Python 是动态类型语言，变量可以存储不同类型的数据
# （但项目开发中推荐变量只存储一种类型的数据）
num = "OK"
print(num)

num = True
print(num)

# 同时为多个变量赋值
a1, a2 = 1, 2
print(a1, a2)
```

![变量示例输出](images/image-20260616164237199.png)

> **💡 技巧**：`Ctrl + D` 在 VS Code / PyCharm 中可以快速复制一行。

### 1.2 标识符命名规则

**标识符**是程序员在代码中为变量、函数、类等元素所起的名字。

| 规则 | 说明 |
|------|------|
| **字符限制** | 只能包含字母（a-z, A-Z）、数字（0-9）、下划线（`_`） |
| **不能数字开头** | `1name` ❌，`name1` ✅ |
| **不能使用关键字** | 如 `True`、`False`、`None`、`and`、`or`、`if`、`else`、`for`、`while` 等 |
| **严格区分大小写** | `age`、`Age`、`AGE` 是三个不同的变量 |

### 1.3 数据类型

![数据类型概览](images/image-20260616185732427.png)

**查看和判断数据类型**：

```python
# 1. type() - 获取数据的类型
print("Hello")
print(type("Hello"))    # <class 'str'>
print(type(None))       # <class 'NoneType'>

num = 10.0
print(type(num))        # <class 'float'>

# 2. isinstance() - 判断数据是否属于指定类型，返回 bool
print(isinstance(10, int))      # True
print(isinstance("Hello", str)) # True
print(isinstance(10, float))    # False
```

![类型判断输出](images/image-20260616192846057.png)

### 1.4 字符串

#### 1.4.1 字符串定义

Python 中字符串可以用**单引号、双引号或三引号**定义：

```python
s1 = "Hello"
s2 = 'Ni Hao'
s3 = """
举头望明月
低头思故乡
"""
print(s1, s2, s3)
```

![字符串输出](images/image-20260616193525562.png)

**常见的转义字符**：

| 转义字符 | 含义 |
|----------|------|
| `\n` | 换行 |
| `\t` | 制表符（Tab） |
| `\\` | 反斜杠本身 |
| `\"` | 双引号 |
| `\'` | 单引号 |

#### 1.4.2 字符串拼接与格式化

**（1）使用 `+` 号拼接**

```python
msg1 = "人生苦短"
msg2 = "我用python"
a = 3
print("龟叔说：" + msg1 + "," + msg2 + str(a))  # 需要手动转换类型
```

![字符串拼接](images/image-20260616203127169.png)

![拼接问题](images/image-20260616211111698.png)

> **问题**：`+` 号只能拼接**字符串**，数字等非字符串类型需要先用 `str()` 转换。

**（2）`%` 占位符格式化**

```python
msg1 = "人生苦短"
msg2 = "我用python"
a = 3
# %s 表示将变量转为字符串放入占位位置
print("龟叔说：%s , %s%s" % (msg1, msg2, a))
```

![%占位符](images/image-20260616211937849.png)

**（3）f-string 格式化（推荐）**

```python
msg1 = "人生苦短"
msg2 = "我用python"
a = 3
# f"内容{变量/表达式}" - Python 3.6+ 支持
print(f"龟叔说：{msg1},{msg2}{a}")
```

![f-string](images/image-20260616212332047.png)

> **推荐使用 f-string**，语法最简洁直观，性能也最好。

### 1.5 输入与输出

| 函数 | 作用 | 语法 |
|------|------|------|
| `input()` | 从键盘获取输入数据 | `变量 = input("提示信息")` |
| `print()` | 将数据输出到控制台 | `print(数据1, 数据2, ...)` |

```python
# input() 获取键盘输入
name = input("请输入你的名字：")
age = input("请输入你的年龄：")
print(f"你的姓名是{name},年龄为{age}")
```

![输入输出](images/image-20260617085635696.png)

> **⚠️ 重要**：无论你通过键盘输入什么类型的数据，`input()` 获取的数据**永远是字符串类型**！如果需要数字，请使用 `int()` 或 `float()` 转换。

### 1.6 运算符

#### 1.6.1 算术运算符

| 运算符 | 含义 | 示例 | 结果 |
|--------|------|------|------|
| `+` | 加 | `3 + 2` | `5` |
| `-` | 减 | `3 - 2` | `1` |
| `*` | 乘 | `3 * 2` | `6` |
| `/` | 除 | `3 / 2` | `1.5`（**结果总是浮点数**） |
| `//` | 整除 | `7 // 3` | `2`（向下取整） |
| `%` | 取余/求模 | `7 % 3` | `1` |
| `**` | 幂指数 | `2 ** 3` | `8` |

**注意事项**：

- **除法** `/` 的结果**永远是浮点数**
- **整除** `//` 正数取整，负数向下取整（`-7 // 3` = `-3`）
- **优先级**：`**` > `*` `/` `//` `%` > `+` `-`

```python
# 案例：输入两个数 x, y，计算 x+y 和 x-y
x = float(input("请输入x的值："))
y = float(input("请输入y的值："))
print("x+y=", x + y)
print("x-y=", x - y)
```

![算术运算](images/image-20260617092022225.png)

![浮点数精度](images/image-20260617092213777.png)

> **⚠️ 浮点数精度问题**：由于计算机底层使用二进制存储，无法精确表示所有小数。例如 `0.1 + 0.2` 可能不等于 `0.3`。涉及精确计算时使用 `decimal` 模块。

#### 1.6.2 赋值运算符

赋值运算符用于将值（或表达式的结果）保存到变量中。

![赋值运算符](images/image-20260617092527628.png)

#### 1.6.3 比较运算符

比较运算符用于比较两个值之间的关系，返回布尔值（`True` / `False`）。

| 运算符 | 含义 |
|--------|------|
| `==` | 等于 |
| `!=` | 不等于 |
| `>` | 大于 |
| `<` | 小于 |
| `>=` | 大于等于 |
| `<=` | 小于等于 |

#### 1.6.4 逻辑运算符

逻辑运算符用于连接多个条件（布尔）表达式。

| 运算符 | 含义 | 说明 |
|--------|------|------|
| `and` | 与 | 两边都为 `True` 才返回 `True` |
| `or` | 或 | 至少一边为 `True` 就返回 `True` |
| `not` | 非 | 取反，`True` 变 `False` |

```python
# 示例
print(True and False)  # False
print(True or False)   # True
print(not True)        # False

# 实际应用
age = 20
has_id = True
if age >= 18 and has_id:
    print("可以进入")
```

---

## 2. 流程控制语句

### 2.1 if 条件判断

**场景**：只有满足指定条件，才执行对应的代码。

![if 结构](images/image-20260617101156527.png)

> Python 中通过**缩进**（4 个空格或 1 个 Tab）来描述代码的归属关系。
> **不要忘记条件后面的冒号 `:`**。

**（1）基本结构 if...else**

```python
# 案例：B 站登录功能
ok_account = "18888888888"
ok_password = "666888"

account = input("请输入你的账号：")
password = input("请输入你的密码：")

if account == ok_account and password == ok_password:
    print("登录成功！")
else:
    print("账号或密码错误！")
```

![if 示例](images/image-20260617101745423.png)

**（2）多分支结构 if...elif...else**

```python
# 判断数字正负
num = int(input("请输入数字："))

if num > 0:
    print("num为正数")
elif num < 0:
    print("num为负数")
else:
    print("num为0")
```

> **执行逻辑**：满足第 1 个条件就不再判断后续；第 1 个不成立才判断第 2 个；都不成立进入 `else`。

**（3）嵌套 if**

```python
"""
三角形类型判断：
- 构成条件：两边之和大于第三边
- 等边三角形：三边都相等
- 等腰三角形：两边相等
- 普通三角形：三边都不相等
"""
a = int(input("请输入a边长："))
b = int(input("请输入b边长："))
c = int(input("请输入c边长："))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("他是等边三角形！")
    elif a == b or a == c or b == c:
        print("他是等腰三角形！")
    else:
        print("他是普通三角形！")
else:
    print("他不是三角形！")
```

### 2.2 match...case 模式匹配

Python 3.10+ 引入了 `match...case`（类似于其他语言中的 `switch...case`）。

**执行流程**：
1. 计算 `match` 指定的表达式值
2. 从上到下依次与 `case` 后面的值匹配
3. 如果都不匹配，进入默认的 `case _`

```python
day = input("请输入星期几(1-7):")

match day:
    case "1":
        print("周一")
    case "2":
        print("周二")
    case "3":
        print("周三")
    case "4":
        print("周四")
    case "5":
        print("周五")
    case "6" | "7":      # 使用 | 匹配多个值
        print("周末")
    case _:               # 默认分支
        print("请正确输入！")
```

> `match...case` 也支持 `if` 条件守卫（Guard）。

![match 守卫](images/image-20260617105152179.png)

### 2.3 while 循环

**基本语法结构**：

![while 结构](images/image-20260617110817638.png)

**while 循环执行流程**：

![while 流程](images/image-20260617110524822.png)

**注意事项**：
- 条件表达式的结果为布尔类型
- 通过缩进表示层级关系
- **规划好循环终止条件**，否则会导致无限循环（死循环）

```python
# 计算 1-100 之间所有偶数的累加之和
i = 2
num = 0
while i <= 100:
    num += i
    i += 2
else:
    print("1-100之间所有偶数的累加之和为：", num)
```

> **while...else**：当循环**正常结束**（非 `break` 退出）时，会执行 `else` 块。

### 2.4 for 循环

`for` 循环是一种**轮询遍历机制**，对一批内容进行**逐个处理**。

**基本结构**：

![for 结构](images/image-20260617111629811.png)

**for 循环执行流程**：

![for 流程](images/image-20260617111500519.png)

**while vs for 的选择**：

| 循环 | 适用场景 | 关注点 |
|------|----------|--------|
| `while` | 循环次数未知，只知道开始/结束条件 | **循环的条件** |
| `for` | 遍历已知数据集或已知次数 | **遍历每个元素** |

#### 2.4.1 range() 函数

`range()` 用于生成指定规则的数字序列。

| 用法 | 说明 | 示例 | 结果 |
|------|------|------|------|
| `range(end)` | 0 到 end（不含 end） | `range(5)` | `0, 1, 2, 3, 4` |
| `range(start, end)` | start 到 end（不含 end） | `range(2, 8)` | `2, 3, 4, 5, 6, 7` |
| `range(start, end, step)` | start 到 end，步长 step | `range(0, 10, 2)` | `0, 2, 4, 6, 8` |

```python
# 案例1：计算 1-100 之间所有奇数之和
total1 = 0
for i in range(1, 100, 2):
    total1 += i
else:
    print("1-100之间所有奇数之和为：", total1)

# 案例2：计算 100-500 之间所有 3 的倍数的数字之和
total2 = 0
for i in range(100, 501):
    if i % 3 == 0:
        total2 += i
else:
    print("100-500之间所有3的倍数的数字之和为：", total2)
```

![for 示例输出](images/image-20260617112954633.png)

### 2.5 嵌套循环

**for 嵌套基本结构**：

![嵌套循环](images/image-20260617141451238.png)

> `print()` 的 `end` 参数：表示每次输出以什么结束，默认 `\n`（换行）。

**（1）打印 5 行 10 列的 `*`**

```python
for i in range(5):
    print("*", end=" ")
    for j in range(10):
        print("*", end=" ")
    print()  # 换行
```

![星号输出](images/image-20260617142857812.png)

**（2）打印 99 乘法表**

```python
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j} x {i} = {i * j}", end="  ")
    print()
```

![99乘法表](images/image-20260617145431582.png)

**（3）打印棋盘格**

```python
for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            print("🖤", end="  ")
        else:
            print("🤍", end="  ")
    print()
```

![棋盘格](images/image-20260617150429963.png)

### 2.6 break 与 continue

| 关键字 | 作用 |
|--------|------|
| `break` | **跳出循环**（`break` 跳出后，`while...else` 中的 `else` 不会执行） |
| `continue` | **跳过本次循环**，直接进入下一次循环 |

```python
"""
登录案例：
- 正确的用户名和密码：admin/666888、zhangsan/123456、taoge/888666
- 登录成功程序结束，失败则继续输入
- 用户名和密码不能为空
"""
while True:
    account = input("请输入您的账号：")
    password = input("请输入您的密码：")

    if account == "" or password == "":
        print("输入的用户名和密码不能为空！")
        continue  # 跳过本次循环，重新输入

    if account == "admin" and password == "666888":
        print("登录成功")
        break  # 登录成功，跳出循环
    else:
        print("用户名或密码错误！")
```

**生成随机数**：

```python
import random

random_number = random.randint(1, 100)  # 生成 1-100 的随机整数
```

---

## 3. 数据存储容器

**数据容器**：一种可以容纳**多份数据**的数据类型。容纳的每一份数据称为一个**元素**，每个元素都可以是任意类型。

**序列类型**：容器中的元素按特定顺序排列、可通过索引访问的容器类型（如列表、字符串、元组）。

### 3.1 列表（list）

#### 3.1.1 列表基本用法

**定义**：`列表名 = [元素1, 元素2, 元素3, ...]`

**特点**：可以存储不同类型的元素、元素有序、可重复、可修改、有索引。

![列表介绍](images/image-20260618085021691.png)

```python
# 列表定义
s = [1, 5, 2, 6, 7, 83, 3]
print(type(s))  # <class 'list'>
print(s)

# 根据索引获取元素（正向索引从 0 开始，反向索引从 -1 开始）
print(s[0])     # 1（第一个元素）
print(s[-7])    # 1（倒数第七个元素）

# 修改元素
s[1] = "ABC"
print(s)

# 删除元素
del s[3]
print(s)
```

![列表操作](images/image-20260618085945547.png)

#### 3.1.2 列表切片

**切片**：对序列数据截取其中一部分的操作。列表、字符串、元组都支持切片。

**语法**：`序列数据[开始索引 : 结束索引 : 步长]`

| 规则 | 说明 |
|------|------|
| **不包含结束索引** | 左闭右开区间 |
| 开始索引未指定 | 默认为 `0` |
| 结束索引未指定 | 默认为序列长度（直到末尾） |
| 步长未指定 | 默认为 `1` |

```python
s = ["A", "B", 1, 2, 3, 4]

print(s[0:4:1])    # ['A', 'B', 1, 2]
print(s[2:6:2])    # [1, 3]
print(s[0:-2:])    # ['A', 'B', 1, 2]（省略步长，默认 1）
```

![切片操作](images/image-20260618092036582.png)

#### 3.1.3 列表常用方法

| 方法 | 说明 |
|------|------|
| `list.append(x)` | 在末尾添加元素 x |
| `list.insert(i, x)` | 在索引 i 处插入元素 x |
| `list.remove(x)` | 删除第一个值为 x 的元素 |
| `list.pop(i)` | 删除并返回索引 i 的元素（默认最后一个） |
| `list.sort()` | 对列表进行原地排序 |
| `list.reverse()` | 反转列表 |
| `list.index(x)` | 返回第一个值为 x 的索引 |
| `list.count(x)` | 统计 x 出现的次数 |
| `len(list)` | 返回列表长度 |

#### 3.1.4 列表案例

**案例1：输入 10 个数字，排序并求最大/最小/平均值**

```python
num_list = []
for i in range(10):
    num = int(input("请输入一个有效数字："))
    num_list.append(num)

print(num_list)
num_list.sort()  # 原地排序
print("最小值为：", num_list[0])
print("最大值为：", num_list[-1])
print("平均值为：", sum(num_list) / len(num_list))
```

> `min()` 和 `max()` 也可以直接获取列表的最大最小值。

**案例2：合并两个列表并去重**

```python
# 方式一：解包（Unpacking）合并
num1_list = [1, 2, 4, 11, 2, 3, 5]
num2_list = [2, 3, 1, 77, 21, 542]
num_list = [*num1_list, *num2_list]  # 解包 + 组包

# 去重
num0_list = []
for i in num_list:
    if i not in num0_list:
        num0_list.append(i)
print(num0_list)

# 方式二：+ 号合并
num_list = num1_list + num2_list
```

#### 3.1.5 列表推导式（List Comprehension）

按照一定规则**快速生成**列表。

**语法**：`[要插入的值 for 变量 in 序列/列表 if 条件判断]`（`if` 条件可选）

```python
# 生成 1-20 的平方列表，筛选出偶数项
num = [i ** 2 for i in range(1, 21)]
print("原列表：", num)

num_list = [i for i in num if i % 2 == 0]
print(num_list)
```

![列表推导式](images/image-20260620095505877.png)

### 3.2 字符串（str）

#### 3.2.1 基本简介

字符串是**字符的容器**，一个字符串中可以存放任意数量的字符。

**特点**：**不可变性**（无法修改）、有序性（支持索引和切片）、可迭代性。

#### 3.2.2 常用方法

| 方法 | 说明 | 示例 |
|------|------|------|
| `s.count(sub)` | 统计子串出现次数 | `"hello".count("l")` → `2` |
| `s.find(sub)` | 查找子串位置（找不到返回 -1） | `"hello".find("e")` → `1` |
| `s.replace(old, new)` | 替换子串 | `"abc".replace("a", "x")` → `"xbc"` |
| `s.split(sep)` | 按分隔符拆分 | `"a,b,c".split(",")` → `["a","b","c"]` |
| `s.strip()` | 去除首尾空白字符 | `" hi ".strip()` → `"hi"` |
| `s.upper()` / `s.lower()` | 大小写转换 |  |
| `s.startswith(prefix)` | 是否以 prefix 开头 | `"hello".startswith("he")` → `True` |

#### 3.2.3 案例：邮箱格式验证

```python
# 验证邮箱格式：包含一个 @ 和至少一个 .
s = str(input("请输入你的邮箱："))
if s.count("@") == 1 and s.count(".") >= 1:
    print("邮箱格式正确！")
else:
    print("邮箱格式错误！")
```

### 3.3 元组（tuple）

#### 3.3.1 元组特点与定义

元组与列表最大的不同：**元组一旦定义完成，不可修改**。

**适用场景**：记录一组不需要修改的信息（如配置、坐标、数据库记录）。

**特点**：可存储不同类型元素、元素可重复、有序、不可修改（支持索引和切片）。

![元组定义](images/image-20260620123627699.png)

> **注意**：定义**单元素元组**时，元素后面必须加逗号：`(100,)`。如果不加逗号，`(100)` 会被当作普通括号表达式。

#### 3.3.2 元组常用方法

| 方法 | 说明 |
|------|------|
| `t.count(x)` | 统计元素 x 出现的次数 |
| `t.index(x)` | 返回第一个值为 x 的索引 |
| `len(t)` | 返回元组长度 |

#### 3.3.3 组包与解包

![组包解包](images/image-20260620153659402.png)

| 概念 | 说明 |
|------|------|
| **组包（Packing）** | 将多个值合并到容器（元组/列表）中 |
| **解包（Unpacking）** | 将容器解开成独立元素，分别赋值给多个变量 |

```python
t1 = (1, 3, 2, 44, 1, 21)

# *a 收集剩余元素（生成列表）
*a, b = t1
print(f"{t1}解包为{a},{b}")  # a = [1, 3, 2, 44, 1], b = 21

# 一一对应解包（数量必须匹配）
a, b, c, d, e, f = t1
print(a, b, c, d, e, f)
```

![解包输出](images/image-20260620154430245.png)

#### 3.3.4 案例：学生成绩统计

```python
student = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72)
)

# 1. 计算每个学生的总分和平均分
print("学号\t姓名\t语文\t数学\t英语\t总分\t平均分")
for id, name, chinese, math, english in student:  # 解包
    total = chinese + math + english
    avg = total / 3
    print(f"{id}\t{name}\t{chinese}\t{math}\t{english}\t{total}\t{avg:.1f}")

# 2. 统计各科最高/最低/平均分
chinese_scores = [s[2] for s in student]
math_scores = [s[3] for s in student]
english_scores = [s[4] for s in student]

print(f"语文最低分: {min(chinese_scores)}, 最高分: {max(chinese_scores)}, "
      f"均分: {sum(chinese_scores)/len(chinese_scores):.1f}")
# ... 数学、英语同理

# 3. 查找平均分 > 90 的优秀学生
print("优秀学生如下：")
for s in student:
    total = s[2] + s[3] + s[4]
    avg = total / 3
    if avg > 90:
        print(f"学号：{s[0]}，姓名：{s[1]}，平均分：{avg:.1f}")
```

![成绩统计](images/image-20260620163815749.png)

### 3.4 集合（set）

#### 3.4.1 集合特点与定义

**集合是一种无序、不可重复、可修改的数据容器。**

![集合定义](images/image-20260620170634440.png)

> **注意**：空集合的定义必须使用 `set()`，**不可以使用 `{}`**（`{}` 表示空字典）。由于集合是无序的，不支持下标索引访问。

#### 3.4.2 集合常用方法

| 方法 | 等价运算符 | 说明 |
|------|-----------|------|
| `s.add(x)` | - | 添加元素 |
| `s.remove(x)` | - | 删除元素（不存在会报错） |
| `s.discard(x)` | - | 删除元素（不存在不报错） |
| `a.union(b)` | `a \| b` | 并集 |
| `a.intersection(b)` | `a & b` | 交集 |
| `a.difference(b)` | `a - b` | 差集（在 a 中但不在 b 中） |
| `a.symmetric_difference(b)` | `a ^ b` | 对称差集（在 a 或 b 中但不同时在两者中） |

#### 3.4.3 案例：学生选课分析

![选课案例](images/image-20260620171316784.png)

```python
# 各选修课学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子", "红蝶", "厉飞雨", "韩立", "曾牛"}
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

# 1. 同时选修了法语和艺术的学生（交集）
print(f"同时选修法语和艺术的学生：{french_set & art_set}")

# 2. 同时选修了所有四门课程的学生
print(f"四门都选的学生：{football_set & basketball_set & french_set & art_set}")

# 3. 选修了足球但没有选修篮球的学生（差集）
print(f"只选足球不选篮球：{football_set - basketball_set}")

# 4. 统计每个学生选修的课程数量
all_set = football_set | basketball_set | french_set | art_set  # 所有学生
all_list = [*football_set, *basketball_set, *french_set, *art_set]  # 展平
for s in all_set:
    print(f"{s}选修了{all_list.count(s)}门课程")
```

### 3.5 字典（dict）

#### 3.5.1 字典介绍与基本语法

Python 中的字典存储的是**键值对（key:value）**类型的数据，根据键（key）快速找到对应的值（value）。

![字典介绍](images/image-20260620194633324.png)

**特点**：
- 键值对存储
- 键（key）不能重复（重复则后面的覆盖前面的）
- 可修改（value 可改，key 不可改）
- key 不能为可变类型（不能为 list、set、dict），value 可以是任何类型
- 没有索引，只根据 key 获取 value

![字典语法](images/image-20260620194833176.png)

#### 3.5.2 字典常用操作

![字典操作](images/image-20260620195551717.png)

| 操作 | 说明 | 示例 |
|------|------|------|
| `d[key]` | 获取/设置值 | `d["name"]`，`d["name"] = "张三"` |
| `d.get(key, default)` | 安全获取值（不存在返回默认值） | `d.get("age", 0)` |
| `d.pop(key)` | 删除并返回值 | `d.pop("name")` |
| `d.keys()` | 获取所有键 | |
| `d.values()` | 获取所有值 | |
| `d.items()` | 获取所有键值对 | |
| `key in d` | 判断键是否存在 | `"name" in d` |

#### 3.5.3 案例：购物车系统

```python
shopping_cart = {}

while True:
    print("""
        ########## 购物车系统 ##########
        #        1.添加购物车          #
        #        2.修改购物车          #
        #        3.删除购物车          #
        #        4.查询购物车          #
        #        5.退出购物车          #
        ###############################
    """)
    op = int(input("请输入你要执行的操作序号："))
    match op:
        case 1:
            n = int(input("请输入你要添加的商品的数量："))
            for i in range(n):
                name = input(f"请输入你要添加的第{i+1}个商品名称：")
                price = float(input(f"请输入你要添加的第{i+1}个商品价格："))
                num = int(input(f"请输入所添加的第{i+1}个商品数量："))
                if name not in shopping_cart:
                    shopping_cart[name] = {"price": price, "num": num}
                    print(f"第{i+1}个商品添加完毕！")
                else:
                    print("商品已存在！")
        case 2:
            name = input("请输入你要修改的商品名称：")
            if name in shopping_cart:
                print(f"{name}单个价格为{shopping_cart[name]['price']}，"
                      f"数量为{shopping_cart[name]['num']}")
                price = float(input("请输入修改后的价格："))
                shopping_cart[name]["price"] = price
                num = int(input("请输入修改后的数量："))
                shopping_cart[name]["num"] = num
                print("已成功修改")
            else:
                print("该商品未找到")
        case 3:
            name = input("请输入你要删除的商品的名称：")
            if name not in shopping_cart:
                print("该商品未找到")
            else:
                shopping_cart.pop(name)
                print("已成功删除！")
        case 4:
            for name in shopping_cart:
                print(f"商品名称:{name}, 商品价格:{shopping_cart[name]['price']}, "
                      f"商品数量:{shopping_cart[name]['num']}")
        case 5:
            break
        case _:
            print("非法操作，请重新输入!")
```

### 3.6 容器总结对比

| 容器 | 有序性 | 可重复 | 可修改 | 索引访问 | 典型场景 |
|------|--------|--------|--------|----------|----------|
| **列表 list** | ✅ 有序 | ✅ 可重复 | ✅ 可修改 | ✅ 有索引 | 存储可变数据集合 |
| **字符串 str** | ✅ 有序 | ✅ 可重复 | ❌ 不可修改 | ✅ 有索引 | 文本处理 |
| **元组 tuple** | ✅ 有序 | ✅ 可重复 | ❌ 不可修改 | ✅ 有索引 | 不可变数据（如配置） |
| **集合 set** | ❌ 无序 | ❌ 不可重复 | ✅ 可修改 | ❌ 无索引 | 去重、集合运算 |
| **字典 dict** | ✅ 有序（3.7+）| ❌ key 不重复 | ✅ 可修改 | ❌ 无索引（用 key 访问） | 键值对映射 |

---

## 4. 函数

**函数**是组织好的、可重复使用的、用来实现特定功能的代码片段。

### 4.1 函数的定义与调用

![函数定义](images/image-20260621101300257.png)

```python
def 函数名(参数列表):
    """文档说明"""
    函数体
    return 返回值
```

> **注意**：参数列表和返回值是可选的（由需求确定）；函数**必须先定义后调用**；函数定义时内部代码不执行，调用时才执行。

```python
def circle_AreaAndLen(r):
    """计算圆的面积和周长"""
    area = 3.14 * r * r
    length = round(2 * 3.14 * r, 1)  # round(x, n) 保留 n 位小数
    return area, length  # 多个返回值用逗号分隔

# 调用
print(circle_AreaAndLen(10))  # (314.0, 62.8)

# 解包接收
area, length = circle_AreaAndLen(10)
print(area, length)
```

![函数输出](images/image-20260621103054981.png)

### 4.2 函数的说明文档（Docstring）

函数的说明文档是写在函数开头、用三个引号包裹的字符串，用于解释函数的功能、参数、返回值等信息。

![docstring 1](images/image-20260621103551591.png)

![docstring 2](images/image-20260621103627058.png)

```python
def add(a, b):
    """
    计算两个数的和

    Args:
        a: 第一个加数
        b: 第二个加数

    Returns:
        两个数的和
    """
    return a + b

# 查看文档
help(add)
print(add.__doc__)
```

### 4.3 变量的作用域（global）

| 变量类型 | 定义位置 | 作用范围 |
|----------|----------|----------|
| **全局变量** | 函数外部定义 | 整个文件（包括函数内）都可以使用 |
| **局部变量** | 函数内部定义 | 只能在该函数内部使用，函数执行完毕后自动销毁 |

![作用域示意](images/image-20260622101703180.png)

```python
# 没有 global 声明 - 函数内修改不影响全局
num = 100

def aa():
    num = 10000  # 这是局部变量，不是全局的 num
    print("num =", num)

aa()           # num = 10000
print("num =", num)  # num = 100（全局变量未改变）
```

![无global](images/image-20260622102329583.png)

```python
# 使用 global 声明 - 函数内修改影响全局
num = 100

def aa():
    global num        # 声明使用全局变量
    num = 10000
    print("num =", num)

aa()           # num = 10000
print("num =", num)  # num = 10000（全局变量被修改）
```

![有global](images/image-20260622102536008.png)

> **注意**：使用 `global` 时需要**先声明，再使用**。

![先声明](images/image-20260622102724218.png)

### 4.4 函数参数详解

#### 4.4.1 传参方式

**（1）位置参数**：按照定义时的参数顺序传递。

![位置参数](images/image-20260622103038291.png)

**（2）关键字参数**：以 `键=值` 的形式传递，不要求顺序。

![关键字参数](images/image-20260622103342293.png)

![关键字参数2](images/image-20260622103816497.png)

```python
def student_info(name, age, city):
    print(f"姓名: {name}, 年龄: {age}, 城市: {city}")

# 位置传参
student_info("张三", 20, "北京")

# 关键字传参
student_info(age=20, city="北京", name="张三")  # 顺序不重要
```

> **注意**：位置参数和关键字参数可以混用，但位置参数必须放在关键字参数**前面**。

#### 4.4.2 默认参数（缺省参数）

在定义函数时为参数提供默认值，调用时可以不传递该参数。

![默认参数](images/image-20260622104006661.png)

```python
def greet(name, greeting="你好"):
    print(f"{greeting}，{name}！")

greet("张三")              # 你好，张三！
greet("李四", "早上好")    # 早上好，李四！
```

> **注意**：默认参数必须放在没有默认值的参数**后面**。

#### 4.4.3 不定长参数（可变参数）

**（1）`*args`：基于位置的不定长参数**

![*args](images/image-20260622104737509.png)

```python
def sum_all(*args):
    """计算任意个数的和"""
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3))       # 6
print(sum_all(1, 2, 3, 4, 5)) # 15
```

> `*args` 将接收的所有位置参数合并封装为一个**元组**。`args` 只是约定俗成的变量名，可以使用任何合法变量名。

**（2）`**kwargs`：基于关键字的不定长参数**

![**kwargs1](images/image-20260622105337561.png)

![**kwargs2](images/image-20260702105835687.png)

```python
def user_info(**kwargs):
    """打印任意关键字参数"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

user_info(name="张三", age=20, city="北京")
```

> `**kwargs` 将接收的所有关键字参数合并封装为一个**字典**。

**两者同时存在时**：`*args` 必须写在 `**kwargs` 前面：

![参数顺序](images/image-20260622110022619.png)

```python
def func(a, b, *args, **kwargs):
    pass

# 完整参数顺序：位置参数 → *args → **kwargs
```

#### 4.4.4 参数类型汇总

![参数类型汇总](images/image-20260622140614292.png)

> 标准参数定义顺序：**位置参数 → 默认参数 → `*args` → `**kwargs`**

### 4.5 匿名函数（lambda）

匿名函数使用 `lambda` 表达式声明，用于**简化简单函数**的编写（适合单行表达式）。

![lambda](images/image-20260622145540759.png)

**语法**：`lambda 参数: 表达式`

```python
# 普通函数写法
def add(a, b):
    return a + b

# lambda 写法
add = lambda a, b: a + b
print(add(1, 2))  # 3
```

> - 函数逻辑简单（单行表达式）且只在一个地方使用时，推荐使用 lambda
> - lambda 中**不需要写 return**，表达式的运行结果就是返回值

**实际应用：作为 `sort()` 的 key 参数**

```python
# 按字符串长度从小到大排序
data_list = ["C", "C++", "Python", "Jack", "PHP", "Java", "Go", "JavaScript", "Rust"]
print(data_list)

data_list.sort(key=lambda item: len(item))
print(data_list)  # ['C', 'Go', 'C++', 'PHP', 'Jack', 'Java', 'Python', 'Rust', 'JavaScript']
```

![lambda排序](images/image-20260622150823902.png)

### 4.6 类型注解（Type Hints）

类型注解是 Python 中的一种语法特性，用于明确标识变量、函数参数和返回值的数据类型，使代码更清晰、更安全、更易维护。

![类型注解1](images/image-20260623142225043.png)

![类型注解2](images/image-20260623142542778.png)

```python
# 变量类型注解
name: str = "张三"
age: int = 20
scores: list[int] = [90, 85, 88]

# 函数参数和返回值类型注解
def add(a: int, b: int) -> int:
    return a + b

# 复杂类型
from typing import list, dict, Optional

def get_user(name: str) -> Optional[dict]:
    """可能返回 None"""
    pass
```

> **注意**：类型注解**只是起到语法提示作用，并不会影响程序运行结果**。即使声明了类型注解，实际类型不符合也不会报错。

![类型注解3](images/image-20260623142601034.png)

![类型注解4](images/image-20260623142621161.png)

![类型注解5](images/image-20260623142637953.png)

---

## 5. 模块与包

![模块介绍1](images/image-20260623155038782.png)

![模块介绍2](images/image-20260623155231961.png)

**模块**：就是一个 Python 文件（`.py`），包含变量、函数、类以及可执行代码。

**作用**：提高代码复用性，降低开发门槛。

### 5.1 自定义模块

当开发复杂项目时，为了让项目结构更清晰，可以将项目拆分为多个模块。

> 每个 Python 文件都可以作为模块，模块名就是文件名。

**示例：my_fun.py**

```python
NAME = "ll"
PI = 3.1415

# 测试代码
print("NAME =", NAME)
```

**示例：main.py**

```python
import my_fun

print("- " * 10)
print("PI =", my_fun.PI)
```

**输出**：

![模块输出](images/image-20260623161835176.png)

> **问题**：被导入模块的顶层代码在导入时也会执行。

**解决方案：使用 `__name__`**

`__name__` 是 Python 中的内置变量，表示当前模块的名字：
- **直接运行**当前模块：`__name__` 的值为 `"__main__"`
- **被导入**时：`__name__` 的值为模块名（文件名）

**修改 my_fun.py**：

```python
NAME = "ll"
PI = 3.1415

# 只有直接运行当前文件时才执行
if __name__ == '__main__':
    print("NAME =", NAME)
```

![name保护](images/image-20260623162754393.png)

### 5.2 包（package）

**包**：本质就是一个文件夹，包含了若干 Python 模块和一个 `__init__.py` 文件。

**作用**：当模块文件较多时，用包来组织管理多个模块。

![包结构](images/image-20260623163215653.png)

#### 包的导入方式

![导入方式1](images/image-20260624091637339.png)

![导入方式2](images/image-20260624091708583.png)

```python
# 方式1：import 包.模块
import my_package.my_module
my_package.my_module.my_func()

# 方式2：from 包 import 模块
from my_package import my_module
my_module.my_func()

# 方式3：from 包.模块 import 具体内容
from my_package.my_module import my_func
my_func()
```

---

## 6. 面向对象基础

**对象**是现实中具体的人/物在程序中的**数字化身**（万物皆对象）。

它把特征（属性）和功能（方法）打包在一起，是面向对象编程的基本单元。**关注的是"谁来帮我做这件事"**。

![面向对象介绍](images/image-20260625092245879.png)

### 6.1 类与对象

| 概念 | 说明 | 类比 |
|------|------|------|
| **类（Class）** | 一组具有相同属性和方法的**模板** | 汽车设计图纸 |
| **对象（Object）** | 类的**实例**，基于类创建出来的具体事物 | 根据图纸造出的汽车 |

![类概念](images/image-20260625092319363.png)

![对象概念](images/image-20260625092359713.png)

> 对象是由类创建出来的，创建过程称为**实例化**。一个类可以创建无数个对象。

### 6.2 类的定义与实例化

**（1）动态添加属性（不推荐）**

![动态属性](images/image-20260702104347246.png)

> 类名遵循**大驼峰命名法**：每个单词首字母大写，无分隔符，如 `UserInfo`、`UserAccount`。

```python
class Car:
    pass

c1 = Car()
c1.color = "blue"      # 动态添加属性
c1.price = 5000000
print(c1)
print(c1.__dict__)     # {'color': 'blue', 'price': 5000000}
```

![动态属性](images/image-20260702105327250.png)

> **`__dict__`** 是 Python 中用户自定义类实例的一个特殊属性，用于以字典形式存储对象的属性。

**（2）定义类时指定实例属性（推荐）**

![实例属性](images/image-20260702110511019.png)

```python
class Car:
    def __init__(self, color, brand, name, price):
        """构造方法 - 创建对象时自动调用"""
        self.color = color
        self.brand = brand
        self.name = name
        self.price = price

c1 = Car("红色", "BMW", "X7", 800000)
```

> `__init__` 方法（构造方法）在创建对象时**自动调用**，用于初始化对象的属性。

### 6.3 实例方法

定义在类中的函数称为**方法**，第一个参数必须是 `self`，指向调用该方法的实例对象。

![实例方法](images/image-20260702113031285.png)

```python
class Car:
    def __init__(self, c_color, c_brand, c_name, c_price):
        self.color = c_color
        self.brand = c_brand
        self.name = c_name
        self.price = c_price

    # 实例方法
    def running(self):
        print(f"{self.brand}{self.name}高速行驶")

    def total_cost(self, discount, rate):
        """计算提车总费用"""
        total_cost = self.price * discount + rate * self.price
        return total_cost

c1 = Car("红色", "BMW", "X7", 800000)
c1.running()
print("总价格为：", c1.total_cost(0.9, 0.1))
```

![实例方法输出](images/image-20260702135818092.png)

### 6.4 魔法方法

魔法方法是以**双下划线开头和结尾**的特殊方法，用于定义类的特殊行为。

> 魔法方法不需要手动调用，Python 会在合适的时机**自动调用**。

（类似于 C++ 中的运算符重载）

![魔法方法2](images/image-20260702154643295.png)

| 魔法方法 | 触发时机 | 说明 |
|----------|----------|------|
| `__init__` | 创建对象时 | 构造方法 |
| `__str__` | `print(obj)` / `str(obj)` | 返回对象的字符串表示 |
| `__eq__` | `obj1 == obj2` | 判断两个对象是否相等 |
| `__lt__` | `obj1 < obj2` | 小于比较（定义 `<` 后 `>` 自动可用） |
| `__len__` | `len(obj)` | 返回对象长度 |
| `__repr__` | 交互环境直接输入对象 | 开发调试用字符串表示 |

```python
class Car:
    def __init__(self, c_color, c_brand, c_name, c_price):
        self.color = c_color
        self.brand = c_brand
        self.name = c_name
        self.price = c_price

    def __str__(self):
        return f"{self.color} {self.brand} {self.name} {self.price}"

    def __eq__(self, other):
        return (self.color == other.color and
                self.brand == other.brand and
                self.name == other.name and
                self.price == other.price)

    def __lt__(self, other):
        return self.price < other.price

c1 = Car("红色", "BMW", "X7", 700000)
c2 = Car("红色", "BMW", "X7", 800000)

print(c1)           # 红色 BMW X7 700000（触发 __str__）
print(c1 == c2)     # False（触发 __eq__）
print(c1 < c2)      # True（触发 __lt__）
```

![魔法方法输出](images/image-20260702155538776.png)

### 6.5 实例属性与类属性

![实例属性vs类属性](images/image-20260702160603902.png)

| 属性类型 | 定义位置 | 所属 | 说明 |
|----------|----------|------|------|
| **实例属性** | `__init__` 中用 `self.xxx` 定义 | 属于每个具体对象 | 各对象独立，互不影响 |
| **类属性** | 直接在类体中定义 | 属于类本身 | 所有实例共享 |

```python
class Car:
    wheels = 4  # 类属性：所有汽车都有 4 个轮子

    def __init__(self, color, brand):
        self.color = color  # 实例属性
        self.brand = brand

c1 = Car("红色", "BMW")
c2 = Car("蓝色", "Audi")

print(c1.wheels)  # 4
print(c2.wheels)  # 4
Car.wheels = 6    # 修改类属性
print(c1.wheels)  # 6（所有实例都受影响）
```

> **查找规则**：通过实例查找属性时，先查实例属性；实例属性不存在时，再查类属性。如果实例属性与类属性同名，**实例属性优先级更高**。

### 6.6 综合案例：教务管理系统

**功能需求**：
1. 添加学生成绩
2. 修改学生成绩
3. 删除学生成绩
4. 查询指定学生成绩
5. 展示全部学生成绩

```python
class Student:
    """学生类"""
    def __init__(self, name, chinese, math, english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    def __str__(self):
        return (f"姓名：{self.name} | 语文：{self.chinese} | "
                f"数学：{self.math} | 英语：{self.english} | "
                f"总分：{self.chinese + self.math + self.english}")

    def update_score(self, chinese=None, math=None, english=None):
        """更新成绩（传入 None 表示不修改该科）"""
        if chinese is not None:
            self.chinese = chinese
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english


class EduManagement:
    """教务管理系统"""
    def __init__(self):
        self.students_list = []  # 存放 Student 对象

    def add_student(self):
        name = input("请输入学生名字：")
        for s in self.students_list:
            if s.name == name:
                print("该学生已存在")
                return
        chinese = int(input("请输入学生语文成绩："))
        math = int(input("请输入学生数学成绩："))
        english = int(input("请输入学生英语成绩："))
        if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
            stu = Student(name, chinese, math, english)
            self.students_list.append(stu)
            print("添加学生信息成功!")
        else:
            print("成绩输入异常，请重新输入 0-100 的值")

    def update_score(self):
        name = input("请输入你要修改的学生的姓名：")
        for s in self.students_list:
            if name == s.name:
                print(s)
                chinese = int(input("请输入修改后的语文成绩："))
                math = int(input("请输入修改后的数学成绩："))
                english = int(input("请输入修改后的英语成绩："))
                if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
                    s.update_score(chinese, math, english)
                    print("修改学生信息成功!")
                    print(f"修改后的成绩：{s}")
                    return
                else:
                    print("成绩输入异常")
                    return
        print("学生不存在")

    def delete_score(self):
        name = input("请输入要删除的学生的姓名：")
        for s in self.students_list:
            if name == s.name:
                self.students_list.remove(s)
                print("删除成功")
                return
        print("不存在该学生")

    def select_student(self):
        name = input("请输入要查询的学生的姓名：")
        for s in self.students_list:
            if name == s.name:
                print(s)
                return
        print("不存在该学生")

    def show_students(self):
        if len(self.students_list) == 0:
            print("系统中没有学生")
            return
        for s in self.students_list:
            print(s)

    def menu(self):
        """主菜单"""
        while True:
            print("""
            ========== 菜单栏 ==========
                1.添加学生成绩
                2.修改学生成绩
                3.删除学生成绩
                4.查询指定学生成绩
                5.展示学生全部成绩
                6.退出系统
            ===========================
            """)
            try:
                num = int(input("请输入你要执行操作的序号："))
                match num:
                    case 1:
                        self.add_student()
                    case 2:
                        self.update_score()
                    case 3:
                        self.delete_score()
                    case 4:
                        self.select_student()
                    case 5:
                        self.show_students()
                    case _:
                        print("退出成功！")
                        break
            except Exception as e:
                print("出现异常，请重新操作，异常信息为：", e)


if __name__ == "__main__":
    edu = EduManagement()
    edu.menu()
```

---

## 7. 异常处理

**异常（Bug）** 是程序运行过程中出现的错误，会中断程序的正常执行流程。

**处理方案**：
1. **不做处理**：程序因异常而中断
2. **捕获异常**：按照预案处理异常，程序继续执行

![异常语法](images/image-20260703105424787.png)

```python
try:
    print("===================")
    # print(my_name)  # NameError
    print(1 / 0)      # ZeroDivisionError
    print("===================")
except NameError as e:
    print("名字不存在，异常信息：", e)
except ZeroDivisionError as e:
    print("除以零错误：", e)
```

> 异常匹配是**从上到下**的，先匹配第一个 `except`，匹配成功则不再继续。

**捕获全部异常**：

```python
try:
    print("===================")
    print(1 / 0)
    print("===================")
except Exception as e:
    print(e)  # 捕获所有异常
```

![异常捕获](images/image-20260703110752017.png)

### 异常传递

异常传递就是异常在函数调用中**层层上报**的过程，直到有人处理它，或者程序崩溃。

![异常传递](images/image-20260703111317826.png)

```python
def func_a():
    1 / 0  # 异常发生

def func_b():
    func_a()  # 异常向上传递

def func_c():
    try:
        func_b()
    except ZeroDivisionError:
        print("捕获到异常！")  # 在合适的地方处理
```

---

## 8. 总结

### 📊 本文知识点全景图

| 章节 | 核心内容 | 重要程度 |
|------|----------|----------|
| **数据类型** | int/float/str/bool/None，type()/isinstance() | ⭐⭐⭐⭐⭐ |
| **字符串** | 定义、拼接（f-string 推荐）、转义字符 | ⭐⭐⭐⭐⭐ |
| **运算符** | 算术/赋值/比较/逻辑运算符，优先级 | ⭐⭐⭐⭐⭐ |
| **流程控制** | if/elif/else、match/case、while、for、嵌套循环 | ⭐⭐⭐⭐⭐ |
| **列表** | 定义、索引、切片、方法、列表推导式 | ⭐⭐⭐⭐⭐ |
| **元组** | 不可变性、解包/组包 | ⭐⭐⭐ |
| **集合** | 无序去重、交集/并集/差集运算 | ⭐⭐⭐ |
| **字典** | 键值对、增删改查 | ⭐⭐⭐⭐⭐ |
| **函数** | 定义、参数（位置/关键字/默认/不定长）、lambda | ⭐⭐⭐⭐⭐ |
| **类型注解** | 语法提示，不改变运行时行为 | ⭐⭐⭐ |
| **模块/包** | import、自定义模块、`__name__`、包的组织 | ⭐⭐⭐⭐ |
| **面向对象** | 类/对象、`__init__`、实例方法、魔法方法、属性 | ⭐⭐⭐⭐ |
| **异常处理** | try/except、异常传递 | ⭐⭐⭐⭐ |

### 🚀 学习建议

1. **多写代码**：编程是实践技能，每个知识点都要亲自敲一遍
2. **理解而非死记**：理解"为什么需要这个特性"比记住语法更重要
3. **由浅入深**：先掌握基础数据类型和控制流，再学习函数和面向对象
4. **阅读错误信息**：报错是最好的老师，仔细阅读 Traceback 信息

---

*本文为 Python 核心语法完全指南，适合零基础入门和系统复习。如果对你有帮助，欢迎点赞收藏～*
