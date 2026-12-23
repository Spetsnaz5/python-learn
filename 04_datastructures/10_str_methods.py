"""
字串常用方法：upper()、lower()、strip()、replace()、startswith()、endswith()、split()、join()
| 方法                         | 說明                                         |
| ---------------------------- | -------------------------------------------- |
| `s.upper()` / `s.lower()`    | 轉大寫 / 小寫（回傳新字串）                  |
| `s.strip()`                  | 去除頭尾空白（也可指定字元，如 `strip("x")`）|
| `s.replace(old, new, n)`     | 取代字串，n 可限制取代次數                   |
| `s.startswith(x)`            | 是否以 x 開頭（x 可為 tuple）                |
| `s.endswith(x)`              | 是否以 x 結尾（x 可為 tuple）                |
| `s.split(sep, maxsplit)`     | 依分隔字元切成 list；不給 sep 則依空白切     |
| `sep.join(list)`             | 用 sep 把 list 內字串接起來                  |

字串是不可變的（immutable），以上方法都回傳新字串，原字串不變。


執行結果（與下方 print 對應）：
```
'Hello, Python World!  '
Hello, Python World!
HELLO, PYTHON WORLD!
hello, python world!
Hello, Python Taipei!
HeLLo, Python World!
True
True
False
['Hello', 'Python World!']
['a', 'b', 'c']
['a', 'b', '', 'c']
['a', 'b,c']
Python is fun
Python-is-fun
1,2,3
['Alice', 'Bob', 'Cindy']
hi
```
"""

# 定義示範字串
s = "  Hello, Python World!  "
print(repr(s.lstrip()))  # 只去左邊空白，repr 可看出尾端空白
print(s.strip())         # Hello, Python World!

# text 為不含前後空白的示範字串
text = "Hello, Python World!"

# 大小寫轉換
# upper() / lower()
print(text.upper())  # HELLO, PYTHON WORLD!
print(text.lower())  # hello, python world!

# replace(old, new, count)：count 可限制取代次數
print(text.replace("World", "Taipei"))  # Hello, Python Taipei!
print(text.replace("l", "L", 2))        # HeLLo, Python World!

# startswith() / endswith()：可傳 tuple 同時檢查多個選項
print(text.startswith("Hello"))     # True
print(text.endswith(("!", "?")))    # True
print(text.startswith("python"))    # False（大小寫有差）

# split 依分隔字元切成 list
# split()：依分隔字元切成 list
print(text.split(", "))       # ['Hello', 'Python World!']
print("a b  c".split())       # ['a', 'b', 'c']：不給參數時，連續空白視為一個分隔
print("a,b,,c".split(","))    # ['a', 'b', '', 'c']：連續分隔符會產生空字串
print("a,b,c".split(",", 1)) # ['a', 'b,c']：maxsplit=1 只切第一次

# join 與 split 相反，把 list 接成字串
# join()：與 split() 相反，把 list 接成字串
words = ["Python", "is", "fun"]
print(" ".join(words))         # Python is fun
print("-".join(words))         # Python-is-fun
print(",".join(str(n) for n in [1, 2, 3]))  # 1,2,3

# 組合應用：去除空白、首字大寫後取得乾淨名稱
# 組合應用：清理 CSV 形式的字串
csv = "  alice , bob ,cindy  "
names = [n.strip().title() for n in csv.split(",")]
print(names)  # ['Alice', 'Bob', 'Cindy']

# strip 指定要移除的字元
# strip() 也可指定要去除的字元
print("xxhixx".strip("x"))  # hi
