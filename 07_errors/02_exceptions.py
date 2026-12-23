"""
例外（Exceptions）總覽

- 例外是「物件」，擁有型別、訊息與 traceback。
- 可以用 isinstance() 或 except 的繼承關係匹配。
- except 子句按宣告順序檢查，第一個匹配的會被執行。

常見例外：
    ValueError         型別對但值不合理           int("abc")
    TypeError          型別不對                  len(3)
    ZeroDivisionError  除以零                    1/0
    IndexError         序列索引超出範圍           [1,2][5]
    KeyError           dict 無此鍵               {}['x']
    AttributeError     物件無此屬性              None.foo
    NameError          變數未定義                print(undef)
    FileNotFoundError  檔案不存在                open("no.txt")
    ImportError        匯入失敗                  import no_mod
    StopIteration      迭代結束
    KeyboardInterrupt  使用者按 Ctrl+C（繼承自 BaseException，不建議隨意捕捉）
"""

# 同一個 except 可匹配多個型別
try:
    # 主動拋出例外
    raise KeyError("x")
# 用括號列出多個型別
except (KeyError, IndexError) as e:
    print("查詢失敗:", type(e).__name__, e)

# 利用繼承關係一次捕捉
# 利用繼承關係：LookupError 可同時捕捉 IndexError 與 KeyError
try:
    # 索引超出範圍，拋出 IndexError（PHP 陣列取不存在的 key 只回傳 null 並給 warning）
    [1, 2][99]
except LookupError as e:        # LookupError 是 IndexError 與 KeyError 的父類
    print("LookupError:", e)

# 重新拋出
# 巢狀 try：內層處理後重拋，交給外層處理
try:
    try:
        # 除以零，拋出 ZeroDivisionError
        1 / 0
    # 內層先處理（例如記錄日誌）
    except ZeroDivisionError:
        print("先記錄日誌...")
        raise                    # 不帶參數 -> 重拋目前例外
# 外層接收被重拋的例外
except ZeroDivisionError as e:
    print("外層收到:", e)
