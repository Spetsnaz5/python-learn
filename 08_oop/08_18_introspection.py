"""
內置函式：hasattr()、setattr()、vars()

- hasattr(obj, name)：判斷物件是否有某屬性或方法，回傳 True / False。
- setattr(obj, name, value)：以字串名稱設定屬性，等同 obj.name = value。
- vars(obj)：回傳物件的 __dict__（實例屬性字典）；沒有 __dict__ 的物件會報 TypeError。
PHP 對照：hasattr ≈ property_exists()；setattr ≈ $obj->{$name} = $value；vars ≈ get_object_vars()。
"""

class User:
    role = "member"                   # 類別變數，不在 vars(實例) 之中

    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hi, {self.name}"


u = User("Alice")

print(hasattr(u, "name"))             # True
print(hasattr(u, "greet"))            # True（方法也是屬性）
print(hasattr(u, "age"))              # False

setattr(u, "age", 20)                 # 等同 u.age = 20
print(u.age)                          # 20

# 依照字串欄位名稱批次設定（常見於把 dict 資料灌進物件）
data = {"email": "alice@example.com", "phone": "0912-000-000"}
for key, value in data.items():
    setattr(u, key, value)

print(vars(u))                        # {'name': 'Alice', 'age': 20, 'email': 'alice@example.com', 'phone': '0912-000-000'}
print(vars(User)["role"])             # member  ← 類別也有 __dict__

try:
    vars(5)                           # int 實例沒有 __dict__
except TypeError as e:
    print("vars() 失敗:", e)
