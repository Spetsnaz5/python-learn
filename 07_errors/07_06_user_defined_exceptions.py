class MyError(Exception):
    """自訂例外類別"""
    pass

# 拋出自訂例外，並用 try/except 捕捉
try:
    raise MyError("這是一個自訂例外")
except MyError as e:
    print("捕捉到自訂例外：", e)