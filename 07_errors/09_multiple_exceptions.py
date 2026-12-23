# 多重例外處理：同一段程式可能拋出不同型別的例外，依型別分別處理（PHP 對應為多個 catch 區塊）

# 示範用函式：依輸入檢查不同錯誤條件，各自拋出對應的例外
def risky_operation(user_input):
    # 型別不是整數時，拋出 TypeError
    if not isinstance(user_input, int):
        raise TypeError("輸入必須是整數")
    # 數值為負數時，拋出 ValueError
    if user_input < 0:
        raise ValueError("輸入不得為負數")
    # 數值為 0 時，拋出 ZeroDivisionError（避免下方除法出錯）
    if user_input == 0:
        raise ZeroDivisionError("除以零")
    return 10 / user_input

# 嘗試執行，並依例外型別分別捕捉
try:
    result = risky_operation(int(input("請輸入整數: "))) # 可輸入 1、0、-1 或 abc 測試各種例外
except TypeError as e:
    print("型別錯誤：", e)
except (ValueError, ZeroDivisionError) as e:
    print("數值或除以零錯誤：", e)