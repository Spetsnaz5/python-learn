"""
del 語句（The del Statement）

- `del` 用來刪除變數名稱、容器中的元素或物件的屬性。
- `del` 並不是一般函式，而是 Python 的刪除敘述（Statement）。
- 刪除變數名稱後，再次存取該名稱會產生 NameError。
- 刪除 List 元素時，可以使用索引指定要刪除的位置。
- 刪除 Dictionary 元素時，可以使用 Key 指定要刪除的鍵值。
- 刪除物件屬性時，可以使用 `del 物件.屬性`。
- 刪除 List 或 Dictionary 中的元素，不會刪除整個容器。
- `del` 刪除的是名稱或物件的參照，不代表物件一定會立即從記憶體中消失。
- 如果物件沒有其他參照，Python 的垃圾回收機制才有機會回收該物件。

常見用法：
| 語法 | 說明 |
| --- | --- |
| `del x` | 刪除變數名稱 x |
| `del fruits[1]` | 刪除 List 索引 1 的元素 |
| `del person["age"]` | 刪除 Dictionary 指定的 Key |
| `del user.age` | 刪除物件的 age 屬性 |
| `del fruits[1:3]` | 刪除 List 指定範圍的元素 |
| `del fruits[:]` | 刪除 List 中的所有元素，但保留 List 本身 |
"""

# ---- 刪除變數 ----

# 建立變數 x
x = 10

# 使用 del 刪除變數名稱 x
del x

# 刪除後再次存取 x，會產生 NameError
# print(x)  # NameError: name 'x' is not defined


# ---- 刪除 List 中的元素 ----

# 建立 List
fruits = ["apple", "banana", "cherry"]

# 根據索引刪除元素
# 索引 1 對應 banana
del fruits[1]

print(fruits)  # ['apple', 'cherry']


# ---- 刪除 Dictionary 中的元素 ----

# 建立 Dictionary
person = {
    "name": "Alice",
    "age": 30
}

# 根據 Key 刪除對應的資料
del person["age"]

print(person)  # {'name': 'Alice'}


# ---- 刪除物件屬性 ----

# 定義 User 類別，用來示範物件屬性的刪除
class User:
    def __init__(self):
        self.name = "Bob"
        self.age = 25
        self.id = 1


# 建立 User 物件
user = User()

# 刪除 user 物件中的 age 屬性
del user.age

# 使用 __dict__ 查看物件目前擁有的實例屬性
print(user.__dict__)
# {'name': 'Bob', 'id': 1}


# ---- 刪除 List 指定範圍 ----

numbers = [1, 2, 3, 4, 5]

# 刪除索引 1 到 2 的元素（不包含索引 3）
del numbers[1:3]

print(numbers)  # [1, 4, 5]


# ---- 清空 List，但保留原本的 List ----

numbers = [1, 2, 3, 4, 5]

# 刪除所有元素
del numbers[:]

print(numbers)  # []