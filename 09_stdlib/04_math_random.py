"""
math / random / statistics

math     數學常數與函式（sqrt, log, sin, gcd, factorial...）
random   偽亂數（可重現：random.seed()）
statistics  基本統計（mean, median, stdev...）

⚠️ random 不具密碼學強度，安全相關用 secrets 模組。
"""

# 匯入 math（數學）、random（偽亂數）、statistics（統計）
import math
import random
import statistics

# ---- math ----
# math.pi、math.e 為數學常數
print("pi =", math.pi, "| e =", math.e)
# math.sqrt 平方根
print("sqrt(2) =", math.sqrt(2))
# math.log(x, base) 指定底數的對數
print("log(100, 10) =", math.log(100, 10))
# math.gcd 最大公因數
print("gcd(12, 18) =", math.gcd(12, 18))
# math.factorial 階乘
print("factorial(5) =", math.factorial(5))
# math.floor 無條件捨去、math.ceil 無條件進位
print("floor(3.7)=", math.floor(3.7), " ceil(3.2)=", math.ceil(3.2))

# ---- random ----
# seed 設定種子，之後產生的亂數序列固定可重現
random.seed(42)                              # 設定種子可重現
# random.random() 產生 [0, 1) 的浮點數
print("random()      =", random.random())   # 0~1
# randint(a, b) 產生 [a, b] 含兩端的整數
print("randint(1,10) =", random.randint(1, 10))
# uniform(a, b) 產生 [a, b] 的浮點數
print("uniform(0,1)  =", random.uniform(0, 1))
# choice 從序列中隨機取一個元素
print("choice        =", random.choice(['a', 'b', 'c']))
# sample(序列, k) 不重複地取 k 個元素
print("sample        =", random.sample(range(10), 3))

nums = [1, 2, 3, 4, 5]
# shuffle 原地打亂 list
random.shuffle(nums)
print("shuffled      =", nums)

# ---- statistics ----
data = [1, 2, 2, 3, 4, 5, 5, 5, 6]
# mean 算術平均數
print("mean   =", statistics.mean(data))
# median 中位數
print("median =", statistics.median(data))
# mode 眾數（出現最多次的值）
print("mode   =", statistics.mode(data))
# stdev 樣本標準差，round(…, 3) 取到小數第三位
print("stdev  =", round(statistics.stdev(data), 3))
