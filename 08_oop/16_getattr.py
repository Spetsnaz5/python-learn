# 定義一個簡單的 Person 類別
class Person:
    # 建構子：建立物件時自動呼叫，設定預設的 name 與 age
    def __init__(self):
        self.name = "Alice"
        self.age = 30

# 建立 Person 的實例
p = Person()

# getattr(物件, 屬性名)：以字串取得屬性值
print(getattr(p, "name"))      # ➜ Alice
print(getattr(p, "age"))       # ➜ 30
print(getattr(p, "gender", "N/A"))  # ➜ N/A（屬性不存在時使用預設值）