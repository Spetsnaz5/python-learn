# lambda 運算式
# lambda 是匿名函式，語法 lambda 參數: 運算式
add = lambda x, y: x + y

print(add(2, 3))  # ➜ 5

# map：將每個元素乘以 2
nums = [1, 2, 3, 4]
# map 對每個元素套用函式，回傳 map 物件，需用 list() 轉換
doubled = list(map(lambda x: x * 2, nums))  # ➜ [2, 4, 6, 8]
print(doubled)

# filter：只取偶數
# filter 保留函式回傳 True 的元素
even = list(filter(lambda x: x % 2 == 0, nums))  # ➜ [2, 4]
print(even)

# reduce：累加總和（需要先 import）
# reduce 將序列逐步合併成單一值
from functools import reduce
total = reduce(lambda x, y: x + y, nums)  # ➜ 10
print(total)
