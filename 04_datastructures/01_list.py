"""
list 有序、可變動的資料結構，可以儲存任意類型的多個項目
| 操作                        | 說明                   |
| --------------------------- | ---------------------- |
| `fruits[0]`                 | 取得第一個元素         |
| `fruits[1:3]`               | 切片從索引 1 到 2      |
| `fruits.append("orange")`   | 加入元素至最後面       |
| `fruits.insert(1, "grape")` | 在索引 1 插入元素      |
| `fruits.extend([1, 2])`     | 將 iterable 加入 list 的尾端 |
| `fruits.remove("banana")`   | 刪除特定元素（第一個） |
| `fruits.pop()`              | 移除並回傳最後一個元素 |
| `fruits.pop(0)`             | 移除並回傳索引 0 的元素 |
| `fruits.index("cherry")`    | 傳回對應元素的索引位置 |
| `fruits.count("apple")`     | 計算元素出現次數       |
| `fruits.reverse()`          | 原地反轉               |
| `fruits.sort()`             | 原地排序（字母或數字）|
| `new_list = fruits.copy()`  | 複製一份新的 list      |
"""

# 變數 fruits 是 list，元素可以是不同型別，最後一個元素本身又是一個 list（巢狀結構）
fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', ['banana', 'kiwi']]
# 逐一走訪 list 的每個元素
for fruit in fruits:
    print(fruit)
    
print(fruits[1])  # apple

print(fruits[1:4])  # ['apple', 'pear', 'banana']

print(fruits[:3])  # ['orange', 'apple', 'pear']

print(fruits[5:])  # ['apple', ['banana', 'kiwi']]

# a、b 兩個 list 用於示範串接
a = [1, 2]
b = [3, 4]
# + 會產生一個新的 list，不改動 a、b
c = a + b
print(c)  # [1, 2, 3, 4]

# 列表推導式（list comprehension）
# 推導式用一行建立平方 list
print([x**2 for x in range(10)])

# 二維 list 轉置（矩陣）
# 二維 list 代表矩陣，外層每個元素是一列
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]

print([[row[i] for row in matrix] for i in range(4)]) # [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]

# 等同以下
# 手動迭代寫法，與上方推導式結果相同
transposed = []
for i in range(4):
    transposed.append([row[i] for row in matrix])

print(transposed)