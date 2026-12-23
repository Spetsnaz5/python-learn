"""
字典推導式（dict comprehension）搭配 zip() 與 enumerate()
| 寫法                                          | 說明                              |
| --------------------------------------------- | --------------------------------- |
| `{k: v for k, v in pairs}`                    | 基本字典推導式                    |
| `{x: f(x) for x in seq if cond}`              | 加上條件過濾                      |
| `{a: b for a, b in zip(keys, values)}`        | 將兩個序列配對成字典              |
| `dict(zip(keys, values))`                     | 同上的簡寫；長度不同時以最短為準  |
| `{v: k for k, v in d.items()}`                | 反轉 key 與 value                 |
| `{i: x for i, x in enumerate(seq, start=1)}`  | 以索引作為 key                    |


執行結果（與下方 print 對應）：
```
{1: 1, 2: 4, 3: 9}
{0: 0, 2: 20, 4: 40}
{'Alice': 88, 'Bob': 95, 'Cindy': 72}
{'Alice': 88, 'Bob': 95, 'Cindy': 72}
{'Alice': 0, 'Bob': 1, 'Cindy': 2}
{1: 'Alice', 2: 'Bob', 3: 'Cindy'}
1. Alice -> 88
2. Bob -> 95
3. Cindy -> 72
{88: 'Alice', 95: 'Bob', 72: 'Cindy'}
{'a': 1, 'b': 2}
```
"""

# 1) 基本字典推導式
# 字典推導式：一行建立 {數字: 平方}
squares = {x: x ** 2 for x in range(1, 4)}
print(squares)  # {1: 1, 2: 4, 3: 9}

# 2) 加上條件過濾
# 推導式加上 if 條件過濾
evens = {x: x * 10 for x in range(6) if x % 2 == 0}
print(evens)  # {0: 0, 2: 20, 4: 40}

# 3) zip() 將兩個序列配對成字典
# 兩個平行的 list
names = ["Alice", "Bob", "Cindy"]
scores = [88, 95, 72]
score_map = {n: s for n, s in zip(names, scores)}
print(score_map)  # {'Alice': 88, 'Bob': 95, 'Cindy': 72}

# dict(zip(...)) 是上一行的簡寫
# dict(zip(...)) 是一行的簡寫
print(dict(zip(names, scores)))  # {'Alice': 88, 'Bob': 95, 'Cindy': 72}

# enumerate 回傳 (索引, 元素)，此處以索引作為 value
# 4) enumerate() 取得索引作為 value
index_map = {name: i for i, name in enumerate(names)}
print(index_map)  # {'Alice': 0, 'Bob': 1, 'Cindy': 2}

# enumerate 的 start=1 讓索引從 1 開始
# 5) enumerate(start=1) 以 1 作為起始索引
numbered = {i: name for i, name in enumerate(names, start=1)}
print(numbered)  # {1: 'Alice', 2: 'Bob', 3: 'Cindy'}

# zip 與 enumerate 可以組合使用
# 6) zip() 與 enumerate() 同時使用
for i, (n, s) in enumerate(zip(names, scores), start=1):
    print(f"{i}. {n} -> {s}")

# 反轉 key 與 value
# 7) 反轉 key 與 value
inverted = {v: k for k, v in score_map.items()}
print(inverted)  # {88: 'Alice', 95: 'Bob', 72: 'Cindy'}

# zip 以最短序列為準，多出的元素會被丟棄
# 8) zip() 以最短的序列為準
print(dict(zip(["a", "b", "c"], [1, 2])))  # {'a': 1, 'b': 2}
