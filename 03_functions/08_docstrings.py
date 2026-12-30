"""
文件字串（Docstrings）

- Docstring 是用來描述模組、函式、類別或方法用途的文件字串。
- Docstring 必須放在模組、函式、類別或方法主體的第一個敘述位置。
- 通常使用三雙引號（\"\"\"）或三單引號（'''）撰寫。
- Docstring 可以描述函式的用途、參數、回傳值及使用方式。
- 可以透過 `__doc__` 屬性取得物件的文件字串。
- Python 的 help() 函式也可以查看物件的說明文件。
"""

# 定義函式，並在函式主體第一行撰寫 docstring
def greet(name):
    """這個函式會顯示問候語。"""
    return f"Hello, {name}!"

# 使用 __doc__ 屬性取得函式的 docstring
print(greet.__doc__)

# 使用 help() 查看函式的說明文件
help(greet)