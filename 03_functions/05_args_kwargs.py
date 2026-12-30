"""
任意參數列表（Arbitrary Argument Lists）

- Python 函式可以使用 `*args` 與 `**kwargs` 接收不固定數量的參數。
- `*args`：收集額外的位置參數（Positional Arguments），並以 tuple（元組）形式儲存。
- `**kwargs`：收集額外的關鍵字參數（Keyword Arguments），並以 dict（字典）形式儲存。
- `args` 與 `kwargs` 是慣用名稱，也可以自行命名，例如 `*numbers`、`**options`。
- `*args` 必須放在 `**kwargs` 之前。
- 函式可以同時使用一般參數、`*args`、僅限關鍵字參數與 `**kwargs`。
- 呼叫函式時，多餘的位置參數會進入 `args`，多餘的關鍵字參數會進入 `kwargs`。
"""

# *args：收集任意數量的位置參數
# 將所有傳入的位置參數收集成 tuple
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))        # 回傳 6
print(add_all(10, 20, 30, 40)) # 回傳 100


# **kwargs：收集任意數量的關鍵字參數
# 將所有傳入的關鍵字參數收集成 dict
def print_user(**kwargs):
    # 使用 items() 取得字典中的鍵與值
    for key, value in kwargs.items():
        print(f"{key} = {value}")

print_user(name="Alice", age=30, role="admin")


# *args 與 **kwargs 混合使用
# a、b 為必要的位置或關鍵字參數
# *args 收集多餘的位置參數
# c 為僅限關鍵字參數，預設值為 0
# **kwargs 收集其餘未指定的關鍵字參數
def example(a, b, *args, c=0, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("c:", c)
    print("kwargs:", kwargs)

# 傳入多個位置參數與關鍵字參數
example(1, 2, 3, 4, 5, c=10, d=20, e=30)