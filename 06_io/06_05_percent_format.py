# %-格式化（舊式 C 語言風格，語法類似 PHP 的 sprintf）
# 注意：新程式碼請優先使用 f-string，%-格式化僅需認得，不建議新寫
# 常用符號：%s 字串、%d 整數、%.2f 浮點數、%% 百分號字元

name = "Alice"
age = 30
price = 3.14159

print("My name is %s and I am %d years old." % (name, age))
print("價格：%.2f" % price)
print("靠右寬10：[%10s]" % name)
print("靠左寬10：[%-10s]" % name)
print("補零：%05d" % 42)
print("百分比：%d%%" % 50)

# 同樣的結果用 f-string 寫法較直觀（推薦）
print(f"My name is {name} and I am {age} years old.")
