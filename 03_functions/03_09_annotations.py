# 函式型別標註（function annotations）
def greet(name: str, age: int) -> str:
    return f"Hello, {name}. You are {age} years old."

print(greet("Alice", 30))  # 輸出：Hello, Alice. You are 30 years old.

# 注意：標註只是提示，Python 執行時不會檢查型別
print(greet("Bob", "thirty"))  # 不會報錯，但型別不符合標註