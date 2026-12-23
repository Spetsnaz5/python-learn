"""
字典 for 迴圈的常見寫法：for k, v in d.items()
| 寫法                             | 說明                                  |
| -------------------------------- | ------------------------------------- |
| `for k in d`                     | 只遍歷 key（等同 `d.keys()`）         |
| `for v in d.values()`            | 只遍歷 value                          |
| `for k, v in d.items()`          | 同時取得 key 與 value（最常用）       |
| `for i, (k, v) in enumerate(d.items())` | 加上索引                       |


執行結果（與下方 print 對應）：
```
name Alice
age 30
city Taipei
1 name Alice
2 age 30
3 city Taipei
Alice
30
Taipei
{'name': 'Alice', 'age': 31, 'city': 'Taipei'}
Bob: 95
Alice: 88
Cindy: 72
u1 Alice
u2 Bob
```
"""

# 定義示範用 dict
person = {"name": "Alice", "age": 30, "city": "Taipei"}

# 1) 最常見：同時取得 key 與 value
# 同時取得 key 與 value
for k, v in person.items():
    print(k, v)

# 2) 加上索引（從 1 開始）
# enumerate 的 start=1 讓索引從 1 開始
for i, (k, v) in enumerate(person.items(), start=1):
    print(i, k, v)

# 3) 只需要 value
# 只取 value
for v in person.values():
    print(v)

# 4) 遍歷時修改「值」是安全的；不可在遍歷中新增或刪除 key（會 RuntimeError）
# 遍歷時修改既有 key 的值是安全的
for k, v in person.items():
    if isinstance(v, int):
        person[k] = v + 1
print(person)

# 5) 依 value 排序後再遍歷（由高到低）
# 依 value 由高到低排序後再遍歷
scores = {"Bob": 95, "Alice": 88, "Cindy": 72}
for name, score in sorted(scores.items(), key=lambda kv: kv[1], reverse=True):
    print(f"{name}: {score}")

# 6) 巢狀字典：外層 items()，內層再取欄位
# 巢狀 dict：外層取 uid，內層取 name
users = {"u1": {"name": "Alice"}, "u2": {"name": "Bob"}}
for uid, info in users.items():
    print(uid, info["name"])
