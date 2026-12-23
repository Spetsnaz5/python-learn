r"""
re：正規表達式

常用函式：
    re.match(p, s)     從字串開頭比對
    re.search(p, s)    在字串中任意位置搜尋第一個匹配
    re.findall(p, s)   回傳所有匹配（list）
    re.finditer(p, s)  回傳所有 match 物件（迭代器）
    re.sub(p, repl, s) 取代
    re.split(p, s)     以 pattern 切分

旗標（flags）：
    re.IGNORECASE / re.MULTILINE / re.DOTALL / re.VERBOSE

常用 meta：
    .  任意字元      \d 數字      \w 字母/數字/底線
    \s 空白          ^  開頭      $  結尾
    *  0+            +  1+        ?  0 或 1
    {n,m}  次數      [] 字元類    () 群組
    (?P<name>...) 具名群組

⚠️ pattern 常含反斜線，建議使用 raw string（r"..."）。
"""

# 匯入 re 正規表達式模組
import re

# 範例字串，之後多個範例共用
text = "Alice: 25, Bob: 30, Charlie: 35"

# findall 抓所有數字
# re.findall 回傳所有符合的字串 list
print(re.findall(r"\d+", text))        # ['25', '30', '35']

# 具名群組 (?P<名稱>...)，可用 group("名稱") 取值
# 具名群組
# finditer 逐一產生 match 物件
for m in re.finditer(r"(?P<name>\w+): (?P<age>\d+)", text):
    print(m.group("name"), "→", m.group("age"))

# 驗證 email（示意用，非嚴謹寫法）
# 驗證 email（示意，非嚴謹寫法）
# re.compile 預先編譯 pattern，可重複使用
EMAIL = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
# 逐一測試兩個字串是否符合 email 格式
for s in ["a@b.com", "not-an-email"]:
    print(s, "→", bool(EMAIL.match(s)))

# re.sub 將符合的部分取代為指定字串
# 取代
print(re.sub(r"\d+", "#", text))        # Alice: #, Bob: #, Charlie: #

# re.split 依 pattern 切分字串
# 切分
print(re.split(r",\s*", text))

# WORD 為已編譯的 pattern 物件，多次呼叫時省去重複解析
# 編譯後重複使用更快
WORD = re.compile(r"\b\w+\b")
print(WORD.findall("Hello, world!"))
