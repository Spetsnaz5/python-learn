"""
List（串列）

- List 是 Python 的內建資料結構，用來儲存多個資料項目。
- List 具有以下特性：
  1. 有序（Ordered）：元素具有固定順序，可以透過索引存取。
  2. 可變動（Mutable）：建立後可以新增、修改或刪除元素。
  3. 允許重複（Duplicates）：可以儲存相同的元素。
  4. 支援不同型別：同一個 List 可以儲存 int、str、float 等不同型別。
  5. 支援巢狀結構（Nested List）：List 的元素也可以是另一個 List。
- List 使用中括號 `[]` 建立，元素之間以逗號分隔。
- 索引（Index）從 0 開始，負數索引則從最後一個元素往前計算。
- 切片（Slicing）可以取得指定範圍的元素，結束索引不包含在結果內。

常用操作：
| 操作 | 說明 |
| --- | --- |
| `fruits[0]` | 取得第一個元素 |
| `fruits[1:3]` | 取得索引 1 到 2 的元素 |
| `fruits.append("orange")` | 在最後面新增元素 |
| `fruits.insert(1, "grape")` | 在索引 1 插入元素 |
| `fruits.extend([1, 2])` | 將 iterable 的元素逐一加入尾端 |
| `fruits.remove("banana")` | 刪除第一個符合的元素 |
| `fruits.pop()` | 移除並回傳最後一個元素 |
| `fruits.pop(0)` | 移除並回傳索引 0 的元素 |
| `fruits.index("cherry")` | 回傳元素第一次出現的索引 |
| `fruits.count("apple")` | 計算元素出現次數 |
| `fruits.reverse()` | 原地反轉元素順序 |
| `fruits.sort()` | 原地排序元素 |
| `new_list = fruits.copy()` | 建立淺層複製的 List |

- 列表推導式（List Comprehension）：使用簡潔語法建立新的 List。
- 二維 List：使用巢狀 List 表示矩陣或表格資料。
- List 轉置（Transpose）：將矩陣的列與欄互換。
"""

# ---- 建立 List 與走訪元素 ----

# 建立 List，元素可以是不同型別，也可以包含另一個 List
fruits = [
    'orange',
    'apple',
    'pear',
    'banana',
    'kiwi',
    'apple',
    ['banana', 'kiwi']
]

# 使用 for 迴圈逐一走訪 List 中的元素
for fruit in fruits:
    print(fruit)


# ---- 索引（Index）與切片（Slicing）----

# 使用索引取得指定位置的元素，索引從 0 開始
print(fruits[1])  # apple

# 取得索引 1 到 3（不包含 4）
print(fruits[1:4])  # ['apple', 'pear', 'banana']

# 從開頭取得索引 0 到 2
print(fruits[:3])  # ['orange', 'apple', 'pear']

# 從索引 5 取得剩餘所有元素
print(fruits[5:])  # ['apple', ['banana', 'kiwi']]


# ---- List 串接 ----

# 建立兩個 List
a = [1, 2]
b = [3, 4]

# 使用 + 串接兩個 List，產生新的 List，不會修改原本的 a、b
c = a + b

print(c)  # [1, 2, 3, 4]


# ---- 列表推導式（List Comprehension）----

# 使用列表推導式建立 0 到 9 的平方數 List
# x**2 表示 x 的平方
# range(10) 產生 0 到 9
print([x**2 for x in range(10)])

# 等同以下一般 for 迴圈寫法
squares = []

for x in range(10):
    squares.append(x**2)

print(squares)


# ---- 二維 List 轉置（Matrix Transpose）----

# 建立一個 3 列 4 欄的二維 List，代表矩陣
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]

# 使用巢狀列表推導式進行轉置
# 外層迴圈逐一走訪原矩陣的欄位索引
# 內層迴圈取得每一列對應欄位的元素
print([
    [row[i] for row in matrix] for i in range(4)
])
# [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]


# 等同以下一般 for 迴圈寫法

# 建立空 List，用來儲存轉置後的矩陣
transposed = []

# 逐一走訪原矩陣的每個欄位
for i in range(4):
    # 取得每一列中相同欄位的元素，組成新的 List
    transposed.append([row[i] for row in matrix])

print(transposed)
# [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]