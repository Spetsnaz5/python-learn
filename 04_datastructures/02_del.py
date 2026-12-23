# x 定義後用 del 刪除變數，之後再存取會拋出 NameError
x = 10
del x
# print(x)  # NameError: name 'x' is not defined

# 刪除 list 中的元素（根據索引）
# list 依索引刪除元素
fruits = ["apple", "banana", "cherry"]
del fruits[1]
print(fruits)  # ➜ ['apple', 'cherry']

# 刪除字典中的鍵
# dict 依鍵刪除
person = {"name": "Alice", "age": 30}
del person["age"]
print(person)  # ➜ {'name': 'Alice'}

# 刪除物件屬性
# 定義一個簡單的類別，用來示範刪除物件屬性
class User:
    def __init__(self):
        self.name = "Bob"
        self.age = 25
        self.id = 1

user = User()
# 刪除實例屬性
del user.age
print(user.__dict__)
