# 函式型別標註（function annotations）
# 參數與回傳值以 : 與 -> 標註型別
def greet(name: str, age: int) -> str:
    return f"Hello, {name}. You are {age} years old."

print(greet("Alice", 30))  # 輸出：Hello, Alice. You are 30 years old.

# 標註僅供參考，這裡傳入字串 "thirty" 也不會報錯（PHP 預設會做型別轉換或拋錯，視 strict_types 而定）
# 注意：標註只是提示，Python 執行時不會檢查型別
print(greet("Bob", "thirty"))  # 不會報錯，但型別不符合標註