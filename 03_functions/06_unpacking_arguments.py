# 解包參數列表
"""
| 符號   | 用途     | 對應收集語法        |
| ---- | ------ | ------------- |
| `*`  | 解包「序列」 | 對應 `*args`    |
| `**` | 解包「字典」 | 對應 `**kwargs` |
"""

# * 解包序列傳入函式
# 被呼叫的目標函式，接收三個位置參數
def add(x, y, z):
    return x + y + z

nums = [1, 2, 3]

# * 把 list 拆開成三個位置參數
print(add(*nums))  # 相當於：add(1, 2, 3)

# ** 解包字典傳入函式
# 接收 name、age 兩個參數
def greet(name, age):
    print(f"{name} is {age} years old.")

info = {"name": "Alice", "age": 30}

# ** 把 dict 拆開成關鍵字參數
greet(**info)  # 相當於：greet(name="Alice", age=30)
