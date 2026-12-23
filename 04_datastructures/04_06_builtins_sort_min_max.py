"""
sorted()、min()、max()、sum() 的 key= 與 reverse= 用法
| 函式                                      | 說明                                        |
| ----------------------------------------- | ------------------------------------------- |
| `sorted(iterable, key=..., reverse=...)`  | 回傳新 list，不改動原資料                   |
| `list.sort(key=..., reverse=...)`         | 原地排序，回傳 None                         |
| `min(iterable, key=...)` / `max(...)`     | 依 key 取最小 / 最大元素                    |
| `sum(iterable, start=0)`                  | 加總；沒有 key=，需先用推導式轉換           |

key= 接受一個函式，Python 會用它的回傳值來比較；PHP 的 `usort($arr, fn($a, $b) => ...)` 做的是類似的事，但 Python 寫法更簡潔。

執行結果（與下方 print 對應）：
```
['Cindy', 'Alice', 'Bob']
['Bob', 'Alice', 'Cindy']
['fig', 'kiwi', 'apple', 'banana']
['Alice', 'Zed', 'bob', 'cindy']
['Alice', 'bob', 'cindy', 'Zed']
Cindy
Bob
banana
2
255
85.0
183
[1, 2, 3]
[1, 2, 3] [3, 1, 2]
None [3, 2, 1]
```
"""

students = [
    {"name": "Alice", "score": 88},
    {"name": "Bob", "score": 95},
    {"name": "Cindy", "score": 72},
]

# sorted() 依分數由低到高排序，回傳新 list，原資料不變
by_score = sorted(students, key=lambda s: s["score"])
print([s["name"] for s in by_score])

# reverse=True 改為由高到低
desc = sorted(students, key=lambda s: s["score"], reverse=True)
print([s["name"] for s in desc])

# key 可以是任何可呼叫物件，例如內建函式 len：依字串長度排序
words = ["banana", "fig", "apple", "kiwi"]
print(sorted(words, key=len))

# 不分大小寫排序：key=str.lower（預設排序會把大寫字母排在前面）
names = ["bob", "Alice", "cindy", "Zed"]
print(sorted(names))
print(sorted(names, key=str.lower))

# min() / max() 同樣支援 key=
print(min(students, key=lambda s: s["score"])["name"])  # Cindy
print(max(students, key=lambda s: s["score"])["name"])  # Bob
print(max(words, key=len))                               # banana
print(min([3, -7, 2], key=abs))                          # 2（比較絕對值）

# sum() 沒有 key=，要先取出數值再加總
scores = [s["score"] for s in students]
print(sum(scores))                # 255
print(sum(scores) / len(scores))  # 85.0
print(sum(s["score"] for s in students if s["score"] >= 80))  # 183

# start 參數可以是空 list，用來串接多個 list
print(sum([[1, 2], [3]], []))  # [1, 2, 3]

# sorted() 與 list.sort() 的差別
nums = [3, 1, 2]
print(sorted(nums), nums)  # [1, 2, 3] [3, 1, 2]：原資料不變
r = nums.sort(reverse=True)
print(r, nums)             # None [3, 2, 1]：原地排序，回傳 None
