# 格式規格（format spec）：f-string 與 format() 共用同一套語法
# 語法：{值:格式規格}，冒號後面的部分就是格式規格
# PHP 對照：sprintf('%.2f', $x)、number_format($n)、str_pad() 的功能都可用格式規格完成

pi = 3.14159265
price = 1234567.891
name = "Bob"
rate = 0.256

# :.2f 取小數點後 2 位（浮點數）
print(f"圓周率取兩位：{pi:.2f}")
print("圓周率取兩位（format）：{:.2f}".format(pi))

# :>10 靠右、:<10 靠左、:^10 置中，寬度皆為 10
print(f"靠右：[{name:>10}]")
print(f"靠左：[{name:<10}]")
print(f"置中：[{name:^10}]")

# :, 千位分隔符號，可與 .2f 合用
print(f"金額：{price:,.2f}")
print(f"整數：{1234567:,}")

# :% 乘以 100 並加上百分號，.1% 取小數 1 位
print(f"比率：{rate:.1%}")

# :08.3f 總寬度 8、小數 3 位、不足處補 0
print(f"補零：{pi:08.3f}")

# 寬度也可以用變數帶入（巢狀大括號）
width = 12
print(f"動態寬度：[{name:>{width}}]")
