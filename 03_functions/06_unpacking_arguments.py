"""
解包參數列表（Unpacking Argument Lists）

- 呼叫函式時，可以使用 `*` 與 `**` 將既有資料解包，轉換成函式所需的參數。
- `*`：將序列（Sequence）中的元素解包成位置參數（Positional Arguments）。
- `**`：將字典（Dictionary）中的鍵值解包成關鍵字參數（Keyword Arguments）。
- `*` 常用於 list、tuple 等可迭代序列。
- `**` 用於 dict，字典的鍵必須是字串，且必須符合函式參數名稱。
- 解包後的參數數量與名稱，必須符合目標函式的參數定義，否則會產生 TypeError。
- 解包是將資料展開後傳入函式，不會直接改變原本的 list、tuple 或 dict。
"""

# * 解包序列傳入函式
# 定義目標函式，接收三個位置參數
def add(x, y, z):
    return x + y + z

# 建立 list，準備將元素解包
nums = [1, 2, 3]

# 使用 * 將 list 解包成三個位置參數
print(add(*nums))  # 等同於：add(1, 2, 3)，結果為 6


# ** 解包字典傳入函式
# 定義目標函式，接收 name、age 兩個參數
def greet(name, age):
    print(f"{name} is {age} years old.")

# 建立 dict，準備將鍵值解包
info = {"name": "Alice", "age": 30}

# 使用 ** 將 dict 解包成關鍵字參數
greet(**info)  # 等同於：greet(name="Alice", age=30)