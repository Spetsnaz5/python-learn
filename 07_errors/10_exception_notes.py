# 例外附註（Exception Notes）：Python 3.11+ 可用 add_note() 為例外補充說明，
# 附註會顯示在 traceback 中，方便除錯（PHP 無直接對應功能）

def divide(a, b):
    # 嘗試做除法，若 b 為 0 會拋出 ZeroDivisionError
    try:
        return a / b
    except ZeroDivisionError as e:
        # 為例外加上附註，說明問題的可能原因
        e.add_note("參數 b 不可以是 0，請確認傳入值")
        # 重新拋出原本的例外，讓外層處理
        raise

# 呼叫函式並捕捉例外
try:
    divide(10, 0)
except ZeroDivisionError as e:
    print(f"錯誤：{e}")
    raise  # 重拋錯誤，traceback 中會看到附註