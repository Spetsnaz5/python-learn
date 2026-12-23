# 輸出 print() 與字串格式化的三種寫法

# 格式化字串（f-string）
user = "Bob"

print(f"Hello, {user}!")

# str.format()：用 {} 佔位，依序填入參數
# str.format() 方法
name = "Alice"
age = 30

print("My name is {} and I am {} years old.".format(name, age))

# {1} {0} 以索引指定參數順序，可任意調換
print("My name is {1} and I am {0} years old.".format(age, name))

# {name} {age} 以關鍵字指定參數，可讀性較高
print("My name is {name} and I am {age} years old.".format(name = "Alice", age = 30))