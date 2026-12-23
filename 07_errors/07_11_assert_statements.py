# assert 陳述式：用來檢查「程式內部不應該發生」的條件（PHP 對應為 assert()）
#
# 用途：驗證開發者的假設，例如函式參數、中間結果是否符合預期。
# 語法：assert 條件, 錯誤訊息（訊息可省略）；條件為假時拋出 AssertionError。

def 計算平均(數字列表):
    assert len(數字列表) > 0, "列表不可為空"  # 假設：列表至少有一個元素
    return sum(數字列表) / len(數字列表)

print("平均值:", 計算平均([1, 2, 3]))  # 條件為真，正常執行

# 條件為假時，assert 拋出 AssertionError，訊息為我們指定的字串
try:
    計算平均([])
except AssertionError as e:
    print("捕捉到 AssertionError:", e)

# 與 raise 的差異：
#   1) assert 是「檢查假設」，raise 是「處理執行期錯誤」（例如使用者輸入不合法）。
#   2) assert 可以被關閉，raise 不會被關閉。
#   3) assert 拋出的是 AssertionError，raise 可以拋出任何例外類別。
#
# 注意：python -O（最佳化模式）會讓所有 assert 陳述式被移除，
# 因此 assert 條件不會被執行、錯誤訊息也不會出現。
# 這代表：不要用 assert 檢查使用者輸入或業務邏輯，這類檢查應使用 if + raise。
# （本檔案刻意不在程式內使用 -O，僅以注解說明。）
