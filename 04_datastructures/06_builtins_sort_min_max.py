"""
sorted()、min()、max()、sum() 是 Python 常用的資料處理函式，
分別用於排序、尋找最大值與最小值，以及計算總和。

主要特性：
1. sorted()：排序可迭代物件，回傳新的 list，不修改原始資料。
2. list.sort()：直接修改原本的 list，排序後回傳 None。
3. min()：取得最小元素，可以使用 key= 指定比較依據。
4. max()：取得最大元素，可以使用 key= 指定比較依據。
5. sum()：將數值加總，可以使用 start= 指定起始值，但不支援 key=。
6. key=：接受一個函式，使用函式的回傳值作為比較依據。
7. reverse=True：反轉排序方向，通常用於由大到小排序。

常用函式：
| 函式 | 說明 |
|---|---|
| `sorted(iterable)` | 排序並回傳新的 list |
| `sorted(iterable, key=...)` | 指定排序依據 |
| `sorted(iterable, reverse=True)` | 由大到小排序 |
| `list.sort()` | 原地排序，回傳 None |
| `min(iterable)` | 取得最小元素 |
| `max(iterable)` | 取得最大元素 |
| `min(iterable, key=...)` | 依條件取得最小元素 |
| `max(iterable, key=...)` | 依條件取得最大元素 |
| `sum(iterable)` | 加總數值 |
| `sum(iterable, start=...)` | 指定加總起始值 |

注意：
- key= 接受函式，不是函式執行後的結果。
- reverse=True 控制排序方向，不是比較條件。
- sum() 沒有 key=，需要先取出要加總的欄位。
- sorted() 適用於可迭代物件；list.sort() 只能用於 list。
"""

# ==================================================
# 1. sorted()：依照指定條件排序
# ==================================================

# 學生資料：list 中每個元素都是 dict
students = [
    {"name": "Alice", "score": 88},
    {"name": "Bob", "score": 95},
    {"name": "Cindy", "score": 72},
]

# key 指定排序依據：
# lambda s: s["score"] 代表取得每位學生的分數
# 預設由小到大排序
by_score = sorted(students, key=lambda s: s["score"])

# 使用 list 推導式取出學生姓名
print([s["name"] for s in by_score])
# ➜ ['Cindy', 'Alice', 'Bob']

# reverse=True：由大到小排序
desc = sorted(
    students,
    key=lambda s: s["score"],
    reverse=True
)

print([s["name"] for s in desc])
# ➜ ['Bob', 'Alice', 'Cindy']


# ==================================================
# 2. key=：指定排序依據
# ==================================================

# key 可以接受內建函式，例如 len
# 依照字串長度由短到長排序
words = ["banana", "fig", "apple", "kiwi"]

print(sorted(words, key=len))
# ➜ ['fig', 'kiwi', 'apple', 'banana']

# 預設字串排序會區分大小寫
names = ["bob", "Alice", "cindy", "Zed"]

print(sorted(names))
# ➜ ['Alice', 'Zed', 'bob', 'cindy']

# 使用 str.lower 將字串轉成小寫後再比較
# 可以達到不區分大小寫的排序效果
print(sorted(names, key=str.lower))
# ➜ ['Alice', 'bob', 'cindy', 'Zed']


# ==================================================
# 3. min() / max()：依照指定條件取得元素
# ==================================================

# min()：依照 score 找出分數最低的學生
print(min(students, key=lambda s: s["score"])["name"])
# ➜ Cindy

# max()：依照 score 找出分數最高的學生
print(max(students, key=lambda s: s["score"])["name"])
# ➜ Bob

# 找出字串長度最長的單字
print(max(words, key=len))
# ➜ banana

# key=abs：使用絕對值作為比較依據
# -7 的絕對值為 7，因此最小絕對值是 2
print(min([3, -7, 2], key=abs))
# ➜ 2


# ==================================================
# 4. sum()：加總數值
# ==================================================

# sum() 不支援 key=
# 如果要加總 dict 中的某個欄位，需要先取出數值

scores = [s["score"] for s in students]

# 計算所有學生的分數總和
print(sum(scores))
# ➜ 255

# 計算平均分數
print(sum(scores) / len(scores))
# ➜ 85.0

# 使用生成器運算式，只加總分數大於等於 80 的學生
print(sum(s["score"] for s in students if s["score"] >= 80))
# ➜ 183


# ==================================================
# 5. sum() 的 start= 參數
# ==================================================

# start 預設為 0
print(sum([1, 2, 3]))
# ➜ 6

# 指定起始值為 10
print(sum([1, 2, 3], start=10))
# ➜ 16

# start 也可以使用空 list
# 將多個 list 串接成一個 list
print(sum([[1, 2], [3]], []))
# ➜ [1, 2, 3]


# ==================================================
# 6. sorted() 與 list.sort() 的差異
# ==================================================

nums = [3, 1, 2]

# sorted()：回傳新的 list，不修改原始資料
print(sorted(nums), nums)
# ➜ [1, 2, 3] [3, 1, 2]

# list.sort()：直接修改原始 list
# reverse=True：由大到小排序
r = nums.sort(reverse=True)

print(r, nums)
# ➜ None [3, 2, 1]