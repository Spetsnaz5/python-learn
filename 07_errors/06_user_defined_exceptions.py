# 自訂例外：繼承 Exception
class MyError(Exception):
    """自訂例外類別"""
    pass

# 拋出自訂例外，並用 try/except 捕捉
# 拋出並捕捉自訂例外
try:
    # 主動拋出 MyError
    raise MyError("這是一個自訂例外")
# 只捕捉 MyError
except MyError as e:
    print("捕捉到自訂例外：", e)