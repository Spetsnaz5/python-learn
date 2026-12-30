"""
函式型別標註（Function Annotations）

- Python 可以在函式定義時，使用型別標註（Type Annotations）描述參數與回傳值的預期型別。
- 參數型別使用冒號 `:` 標註，例如 `name: str`。
- 回傳值型別使用箭頭 `->` 標註，例如 `-> str`。
- 型別標註只提供型別提示，不會在 Python 執行時自動檢查或限制型別。
- 即使傳入的資料型別與標註不符，Python 預設仍會執行函式，不會因此直接產生 TypeError。
- 可以透過 `__annotations__` 屬性取得函式的型別標註資訊。
- 型別標註可搭配 IDE、靜態型別檢查工具（例如 mypy、Pyright）協助檢查程式碼。
"""

# 定義函式，使用型別標註描述參數與回傳值
# name 預期為 str，age 預期為 int，回傳值預期為 str
def greet(name: str, age: int = 10) -> str:
    return f"Hello, {name}. You are {age} years old."

# 傳入符合型別標註的參數
print(greet("Alice", 30))
# 輸出：Hello, Alice. You are 30 years old.


# 型別標註不會在 Python 執行時自動檢查型別
# age 標註為 int，但這裡傳入字串 "thirty"
# Python 仍會正常執行，只是實際型別與標註不一致
print(greet("Bob", "thirty"))
# 輸出：Hello, Bob. You are thirty years old.


# 使用 __annotations__ 取得函式的型別標註資訊
print(greet.__annotations__)
# 輸出：{'name': <class 'str'>, 'age': <class 'int'>, 'return': <class 'str'>}