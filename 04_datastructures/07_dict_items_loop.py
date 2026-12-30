"""
字典（Dictionary）的 for 迴圈遍歷

字典可以使用 for 迴圈逐筆取得資料，常見寫法如下：

| 寫法                                      | 說明                                  |
| ----------------------------------------- | ------------------------------------- |
| `for k in d`                              | 只遍歷 key（等同 `d.keys()`）         |
| `for k in d.keys()`                       | 只遍歷 key                            |
| `for v in d.values()`                     | 只遍歷 value                          |
| `for k, v in d.items()`                   | 同時取得 key 與 value（最常用）       |
| `for i, (k, v) in enumerate(d.items())`   | 同時取得索引、key 與 value            |

常見方法：
- `keys()`：取得所有 key。
- `values()`：取得所有 value。
- `items()`：取得所有 (key, value) 配對。
- `enumerate()`：額外取得遍歷時的索引。
- `sorted()`：排序後回傳新的結果，不會修改原字典。

注意事項：
1. Python 3.7 起，字典會保留插入順序。
2. 遍歷時修改既有 key 對應的 value 通常是安全的。
3. 遍歷時新增或刪除 key，可能引發 RuntimeError。
4. 若需要新增或刪除 key，可以先使用 `list(d.items())` 建立副本再遍歷。
5. 使用 `sorted(d.items(), key=lambda x: x[1])` 可以依照 value 排序。
"""

# 定義示範用 dict
person = {"name": "Alice", "age": 30, "city": "Taipei"}

# 1) 同時取得 key 與 value：items()
# items() 每次提供一組 (key, value)，可以直接解包
for k, v in person.items():
    print(k, v)


# 2) 使用 enumerate() 加上索引
# start=1 讓索引從 1 開始，i 是遍歷順序，不是字典的 key
for i, (k, v) in enumerate(person.items(), start=1):
    print(i, k, v)


# 3) 只需要 value：values()
# 不需要 key 時，可以直接遍歷 values()
for v in person.values():
    print(v)


# 4) 遍歷時修改既有 value
# isinstance() 判斷 value 是否為整數，是的話就加 1
# 修改既有 key 對應的 value 通常安全，但不要在遍歷時新增或刪除 key
for k, v in person.items():
    if isinstance(v, int):
        person[k] = v + 1

print(person)


# 5) 依照 value 排序後再遍歷（由高到低）
# lambda kv: kv[1] 代表以 value 作為排序依據
# reverse=True 代表由大到小排序
scores = {"Bob": 95, "Alice": 88, "Cindy": 72}

for name, score in sorted(
    scores.items(),
    key=lambda kv: kv[1],
    reverse=True
):
    print(f"{name}: {score}")


# 6) 巢狀字典遍歷
# 外層 items() 取得 uid 和內層字典 info
# 再透過 info["name"] 取得內層的 name
users = {
    "u1": {"name": "Alice"},
    "u2": {"name": "Bob"}
}

for uid, info in users.items():
    print(uid, info["name"])