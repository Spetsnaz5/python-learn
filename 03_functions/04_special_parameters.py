# 特殊參數
"""
特殊參數（Special Parameters）

- Python 函式可以透過 `/` 與 `*` 限制參數的傳遞方式。
- `/`：符號前面的參數只能使用位置參數（Positional Arguments）傳入。
- `*`：符號後面的參數只能使用關鍵字參數（Keyword Arguments）傳入。
- `/` 與 `*` 之間的參數，可以同時使用位置參數或關鍵字參數傳入。
- 如果沒有使用 `/` 或 `*` 限制，參數預設可以使用位置或關鍵字方式傳入。
- `/` 語法從 Python 3.8 開始支援。
- `*` 作為單獨符號時，用來分隔位置參數與僅限關鍵字參數。
"""

# `/` 之前的參數 name 僅能以位置參數傳入
def greet(name, /):
    print(f"Hello {name}")

greet("Alice")     # 正確：使用位置參數
# greet(name="Bob")  # 錯誤：name 只能使用位置參數傳入


# `*` 之後的參數 name 僅能以關鍵字參數傳入
def greet2(*, name):
    print(f"Hello {name}")

greet2(name="Alice") # 正確：使用關鍵字參數
# greet2("Bob")        # 錯誤：name 不能使用位置參數傳入


# 同時使用 `/` 與 `*`
# a、b 只能使用位置參數
# c、d 可以使用位置或關鍵字參數
# e、f 只能使用關鍵字參數
def func(a, b, /, c, d=1, *, e, f=2):
    print(a, b, c, d, e, f)

# 使用位置參數與關鍵字參數混合傳入
func(1, 2, 3, d=4, e=5, f=6)  # 正確

# a、b 使用關鍵字參數，違反 `/` 的限制
# func(a=1, b=2, c=3, e=5)   # TypeError

# e、f 使用位置參數，違反 `*` 的限制
# func(1, 2, 3, 4, 5, 6)     # TypeError