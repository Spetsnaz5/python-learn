# 文件字串（docstring）

# 函式的 docstring 放在第一行，可用 __doc__ 取得
def greet(name):
    """這個函式會顯示問候語。"""
    return f"Hello, {name}!"

# 印出函式的 docstring
print(greet.__doc__)