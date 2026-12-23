"""
dictionary 是一種用來儲存「鍵值對」的資料結構，也稱為 dict。它非常適合用來表示「對應關係」，例如姓名對電話、ID 對物件、設定名稱對值等等。
| 操作                              | 說明                         |
| --------------------------------- | ---------------------------- |
| `person["name"]`                  | 取得指定鍵的值               |
| `person["age"] = 26`              | 設定或更新指定鍵的值         |
| `person.get("gender", "unknown")` | 安全取得鍵值（若無則回預設） |
| `person.keys()`                   | 回傳所有鍵                   |
| `person.values()`                 | 回傳所有值                   |
| `person.items()`                  | 回傳所有鍵值對               |
| `"name" in person`                | 測試鍵是否存在               |
| `person.update({"age": 30})`      | 批次更新鍵值                 |
| `person.pop("age")`               | 移除指定鍵並回傳其值         |
| `person.popitem()`                | 移除並回傳最後一對鍵值       |
| `del person["name"]`              | 刪除指定鍵                   |
| `person.clear()`                  | 清空所有鍵值                 |
| `len(person)`                     | 取得鍵值對個數               |
| `new_dict = person.copy()`        | 複製一份新的 dict            |
| `dict()`                          | 建立空字典                   |
"""

# 定義 dict，鍵為字串、值可為不同型別
person = {
    "name": "Alice",
    "age": 30,
    "city": "Taipei"
}

# 以鍵取值
print(person["name"])  # ➜ Alice

# 使用 .get() 可避免找不到時發生錯誤
print(person.get("gender"))       # ➜ None
print(person.get("gender", "N/A"))  # ➜ N/A

# 修改與新增鍵值
person["age"] = 31       # 修改
person["gender"] = "F"   # 新增
print(person)  # ➜ {'name': 'Alice', 'age': 31, 'city': 'Taipei', 'gender': 'F'}

# 刪除鍵
# 刪除
del person["city"]
person.pop("age")

# 清空 dict 的方法
# 清空
# dict.clear()

# 檢查 key 是否存在
# 檢查鍵是否存在
if "name" in person:
    print("Yes")

# 遍歷
# 直接迭代 dict 會得到鍵
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(f"{key} ➜ {value}")
    
# dict() 建構式以關鍵字參數建立字典
# dict() 建構式，用關鍵字參數建立字典
dict(sape=4139, guido=4127, jack=4098) # ➜ {'sape': 4139, 'guido': 4127, 'jack': 4098}

# 字典推導式（dict comprehension）
print({x: x**2 for x in (2, 4, 6)}) # {2: 4, 4: 16, 6: 36}

# 以 not 判斷 dict 是否為空
# 檢查 dict 是否為空
if not person:
    print(person)