"""
程式碼風格（PEP 8）

- PEP 8 是 Python 官方建議的程式碼風格指南，目的是讓程式碼更容易閱讀、維護與協作。
- 縮排使用 4 個空格，不要混用 Tab 與空格。
- 每行程式碼建議不超過 79 個字元；註解與 Docstring 建議不超過 72 個字元。
- 函式與類別定義前後各空兩行；類別內的方法之間空一行。
- 匯入模組時，依照標準函式庫、第三方套件、本地模組的順序排列，各組之間空一行。
- 命名慣例：
  - 變數、函式、模組：snake_case（小寫加底線）。
  - 類別：CapWords（每個單字首字母大寫）。
  - 常數：UPPER_CASE_WITH_UNDERSCORES（大寫加底線）。
  - 單底線 `_name`：表示非公開用途的命名慣例。
  - 雙底線 `__name`：在類別中會觸發名稱改寫（Name Mangling）。
- 與 None 比較時，使用 `is` 或 `is not`，不要使用 `==` 或 `!=`。
- 布林值判斷直接使用 `if flag:` 或 `if not flag:`，不需要寫 `if flag == True:`。
- 避免使用 list、dict、set 等可變物件作為函式的預設參數值，避免不同呼叫共用同一個物件。
- 字串格式化優先使用 f-string（Python 3.6+）。
- 開啟檔案時優先使用 `with`，確保檔案使用完畢後能自動關閉。
- 可以使用 Black、Ruff 等工具自動格式化程式碼，並使用靜態檢查工具維持程式碼品質。
"""

# ---- 命名範例 ----

# 常數使用全大寫與底線命名
MAX_RETRY = 3

# 類別名稱使用 CapWords
class HttpClient:

    # 方法名稱使用 snake_case
    def send_request(self):
        # pass 為佔位語句，表示此方法暫時沒有實作
        pass


# ---- 與 None 比較 ----

value = None

# 使用 is 判斷是否為 None
if value is None:
    pass

# 不建議使用 == 比較 None
# if value == None:
#     pass


# ---- 可變預設值陷阱 ----

# 錯誤示範：
# 預設參數 [] 只會在函式定義時建立一次。
# 後續呼叫若沒有指定 target，會持續共用同一個 list。
def bad_append(item, target=[]):
    target.append(item)
    return target


print(bad_append(1))  # [1]
print(bad_append(2))  # [1, 2]，沿用上一次呼叫的 list


# 正確寫法：
# 使用 None 作為預設值，並在函式內建立新的 list。
def good_append(item, target=None):
    if target is None:
        target = []

    target.append(item)
    return target


print(good_append(1))  # [1]
print(good_append(2))  # [2]


# ---- 字串格式化 ----

name = "Alice"
age = 30

# 使用 f-string 插入變數
message = f"{name} is {age} years old."

print(message)


# ---- 布林值判斷 ----

is_active = True

# 直接判斷布林值
if is_active:
    print("Account is active.")

# 判斷布林值是否為 False
if not is_active:
    print("Account is inactive.")


# ---- 使用 with 開啟檔案 ----

# with 可以確保離開區塊後自動關閉檔案
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python!")