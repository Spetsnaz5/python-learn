# print() 的 sep 與 end 參數
# sep：多個值之間的分隔字串，預設為一個空白 " "
# end：print() 最後附加的字串，預設為換行 "\n"
# PHP 對照：echo 沒有 sep/end 參數，多個值需自己用 . 拼接或用 implode()

print("a", "b", "c")
print("a", "b", "c", sep="-")
print("2026", "12", "23", sep="/")

# end="" 不換行，後續輸出會接在同一行
print("沒有換行", end="")
print("接在同一行")

# 迴圈中常用 end=" " 在同一行輸出多個值
for i in range(3):
    print(i, end=" ")
print()

# 同時使用 sep 與 end
print("第一段", end=" | ")
print("第二段")
print("a", "b", sep="", end="!\n")
