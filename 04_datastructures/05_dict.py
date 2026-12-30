"""
Dictionary（字典），也稱為 dict，是一種用來儲存「鍵值對（Key-Value）」的資料結構。

主要特性：
1. 鍵值對：每筆資料由 Key（鍵）與 Value（值）組成。
2. Key 唯一：同一個字典不能有重複的 Key，重複指定時會覆蓋原本的值。
3. Value 可以重複：不同的 Key 可以對應相同的 Value。
4. 有序：Python 3.7 起，dict 保證保留鍵值對的插入順序。
5. 可變動：可以新增、修改、刪除鍵值對。
6. Key 必須可雜湊（hashable）：例如 int、str、tuple（內部元素也必須可雜湊）。
7. Value 可以是任意型別：包含 list、dict、set、tuple 或自訂物件。
8. 透過 Key 存取資料：不使用數字索引，而是使用指定的 Key。

常見用途：
- 儲存使用者資料，例如姓名、年齡、地址。
- 建立 ID 與物件的對應關係。
- 儲存程式設定與參數。
- 統計資料出現次數。
- 將資料整理成 JSON 常見的鍵值結構。

常用操作：
| 操作 | 說明 |
|---|---|
| `person["name"]` | 取得指定 Key 的 Value |
| `person["age"] = 26` | 新增或修改鍵值 |
| `person.get("gender")` | 安全取得 Value，不存在回傳 None |
| `person.get("gender", "unknown")` | 不存在時回傳預設值 |
| `person.keys()` | 取得所有 Key |
| `person.values()` | 取得所有 Value |
| `person.items()` | 取得所有 Key-Value 配對 |
| `"name" in person` | 判斷 Key 是否存在 |
| `person.update({...})` | 批次新增或更新鍵值 |
| `person.pop("age")` | 刪除指定 Key，並回傳 Value |
| `person.popitem()` | 移除並回傳最後插入的鍵值對 |
| `del person["name"]` | 刪除指定 Key |
| `person.clear()` | 清空字典 |
| `len(person)` | 取得鍵值對數量 |
| `person.copy()` | 建立淺拷貝 |
| `dict()` | 建立空字典 |
"""

# ==================================================
# 1. 建立 dict
# ==================================================

# 使用大括號 {} 建立字典
# 每筆資料由 Key: Value 組成
person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# Key 通常使用字串，也可以使用其他可雜湊型別
# Value 可以是不同資料型別
data = {
    "id": 1001,
    "name": "Alice",
    "scores": [80, 90, 95],
    "active": True
}


# ==================================================
# 2. 透過 Key 取得 Value
# ==================================================

person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# 使用 [] 透過 Key 取得對應的 Value
print(person["name"])  # ➜ Alice

# 如果 Key 不存在，會產生 KeyError
# print(person["gender"])
# ❌ KeyError: 'gender'

# 使用 get() 安全取得 Value
# 如果 Key 不存在，預設回傳 None
print(person.get("gender"))  # ➜ None

# 可以指定 Key 不存在時的預設值
print(person.get("gender", "N/A"))  # ➜ N/A


# ==================================================
# 3. 新增與修改鍵值
# ==================================================

person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# 如果 Key 已經存在，就修改原本的 Value
person["age"] = 31

# 如果 Key 不存在，就新增一筆鍵值對
person["gender"] = "F"

print(person)
# ➜ {'name': 'Alice', 'age': 31, 'city': 'Taipei', 'gender': 'F'}


# ==================================================
# 4. 批次新增與更新
# ==================================================

person = {
    "name": "Alice",
    "age": 30
}

# update() 可以一次新增或更新多筆資料
person.update({
    "age": 31,       # 已存在：更新 Value
    "city": "Taipei" # 不存在：新增 Key
})

print(person)
# ➜ {'name': 'Alice', 'age': 31, 'city': 'Taipei'}


# ==================================================
# 5. 刪除鍵值
# ==================================================

person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# del：刪除指定 Key 及其 Value
del person["city"]

# pop()：刪除指定 Key，並回傳被刪除的 Value
age = person.pop("age")

print(age)     # ➜ 30
print(person)  # ➜ {'name': 'Alice'}

# pop() 可以設定 Key 不存在時的預設回傳值
gender = person.pop("gender", "unknown")

print(gender)  # ➜ unknown

# popitem()：移除並回傳最後插入的鍵值對
person["city"] = "Taipei"
item = person.popitem()

print(item)    # ➜ ('city', 'Taipei')
print(person)  # ➜ {'name': 'Alice'}

# clear()：清空所有鍵值對
person.clear()

print(person)  # ➜ {}


# ==================================================
# 6. 判斷 Key 是否存在
# ==================================================

person = {
    "name": "Alice",
    "age": 30
}

# in 判斷的是 Key 是否存在，不是 Value
if "name" in person:
    print("Yes")  # ➜ Yes

# not in 判斷 Key 是否不存在
if "gender" not in person:
    print("Gender not found")  # ➜ Gender not found

# 如果要判斷 Value 是否存在，可以使用 values()
if "Alice" in person.values():
    print("Value exists")  # ➜ Value exists


# ==================================================
# 7. 遍歷 dict
# ==================================================

person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# 直接使用 for 迴圈，取得的是 Key
for key in person:
    print(key)

# 輸出：
# name
# age
# city

# 透過 Key 取得對應的 Value
for key in person:
    print(key, person[key])

# 使用 items() 同時取得 Key 和 Value
for key, value in person.items():
    print(f"{key} ➜ {value}")

# 輸出：
# name ➜ Alice
# age ➜ 30
# city ➜ Taipei

# 只遍歷 Key
for key in person.keys():
    print(key)

# 只遍歷 Value
for value in person.values():
    print(value)


# ==================================================
# 8. dict() 建構式
# ==================================================

# 使用 dict() 建立空字典
empty = dict()

# 使用關鍵字參數建立字典
# 注意：這種方式的 Key 必須符合 Python 識別字命名規則
person = dict(
    name="Alice",
    age=30,
    city="Taipei"
)

print(person)
# ➜ {'name': 'Alice', 'age': 30, 'city': 'Taipei'}

# 也可以使用 tuple 組成的序列建立字典
items = [
    ("name", "Alice"),
    ("age", 30)
]

person = dict(items)

print(person)
# ➜ {'name': 'Alice', 'age': 30}


# ==================================================
# 9. 字典推導式（Dict Comprehension）
# ==================================================

# 語法：
# {Key 表達式: Value 表達式 for 變數 in 可迭代物件}

# 將數字作為 Key，平方結果作為 Value
squares = {x: x**2 for x in (2, 4, 6)}

print(squares)
# ➜ {2: 4, 4: 16, 6: 36}

# 搭配條件篩選
squares = {x: x**2 for x in range(1, 6) if x % 2 == 0}

print(squares)
# ➜ {2: 4, 4: 16}


# ==================================================
# 10. 判斷 dict 是否為空
# ==================================================

person = {}

# 空字典在布林判斷中會視為 False
if not person:
    print("Dictionary is empty")
    # ➜ Dictionary is empty

# 非空字典會視為 True
person = {"name": "Alice"}

if person:
    print("Dictionary is not empty")
    # ➜ Dictionary is not empty

# 也可以使用 len() 判斷
print(len(person))  # ➜ 1