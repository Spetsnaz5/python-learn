"""
Lambda 運算式（Lambda Expressions）

- lambda 是匿名函式（Anonymous Function），不需要使用 def 定義函式名稱。
- 語法格式：lambda 參數: 運算式。
- lambda 可以接收多個參數，但只能包含一個運算式，並自動回傳運算結果。
- lambda 適合用於簡短、一次性的函式，常搭配 map()、filter() 等函式使用。
- map()：將指定函式套用到可迭代物件的每個元素，回傳 map 物件。
- filter()：依照指定函式的判斷結果，保留回傳 True 的元素，回傳 filter 物件。
- reduce()：將可迭代物件中的元素逐步合併，最後產生單一結果，需要從 functools 匯入。
- map() 與 filter() 回傳的是迭代器，通常使用 list() 將結果轉換成列表。
"""

# lambda：定義匿名函式
# 語法為 lambda 參數: 運算式
# 接收 x、y 兩個參數，回傳兩數相加的結果
add = lambda x, y: x + y

print(add(2, 3))  # 回傳 5


# map：將每個元素套用指定函式
nums = [1, 2, 3, 4]

# 將 nums 中的每個元素乘以 2
# map() 對每個元素執行 lambda 函式，回傳 map 物件
# 使用 list() 將 map 物件轉換成 list
doubled = list(map(lambda x: x * 2, nums))

print(doubled)  # 回傳 [2, 4, 6, 8]


# filter：篩選符合條件的元素
# 保留 lambda 判斷結果為 True 的元素
# x % 2 == 0 用來判斷 x 是否為偶數
even = list(filter(lambda x: x % 2 == 0, nums))

print(even)  # 回傳 [2, 4]


# reduce：將所有元素逐步合併成單一結果
# reduce() 需要從 functools 模組匯入
from functools import reduce

# 將 nums 中的元素依序累加
# 第一次：1 + 2 = 3
# 第二次：3 + 3 = 6
# 第三次：6 + 4 = 10
total = reduce(lambda x, y: x + y, nums)

print(total)  # 回傳 10