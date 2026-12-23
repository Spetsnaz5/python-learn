"""
itertools / functools：函式式工具

itertools（迭代器工具）：
    count(start, step)     無限計數
    cycle(iter)            循環
    repeat(x, n)
    chain(a, b, ...)       串接
    islice(it, stop)       切片
    takewhile / dropwhile  條件取/丟
    groupby(iter, key)     連續分組（注意：先排序！）
    product / permutations / combinations
    accumulate(iter, func) 累積（預設加總）

functools：
    reduce(f, iter, init)  聚合
    partial(f, *args)      固定部分參數
    lru_cache / cache      記憶化（函式結果快取）
    cmp_to_key             舊式比較函式 -> key 函式
    wraps                  裝飾器保留原函式 metadata
"""

# 匯入 itertools 與 functools（以別名 it、ft 使用）
import itertools as it
import functools as ft

# ---- itertools ----
# count(10, 2) 無限計數（從 10 開始，每次 +2），islice 取前 5 個
print(list(it.islice(it.count(10, 2), 5)))          # [10, 12, 14, 16, 18]
# chain 依序串接多個可迭代物件
print(list(it.chain([1, 2], [3, 4], [5])))          # [1, 2, 3, 4, 5]
# accumulate 累積加總，預設運算為加法
print(list(it.accumulate([1, 2, 3, 4])))            # [1, 3, 6, 10]
# combinations 不重複的組合（不考慮順序）
print(list(it.combinations("ABCD", 2)))             # [('A','B'), ('A','C'), ...]
# product 笛卡兒積，repeat=3 表示三位數的所有組合
print(list(it.product([0, 1], repeat=3)))           # 二進位三位數

# groupby 只會合併「相鄰」且 key 相同的元素，所以要先排序
# groupby 必須先排序
# 範例資料：(分組鍵, 值) 的 tuple
data = [("A", 1), ("A", 2), ("B", 3), ("B", 4), ("A", 5)]
# 依第一個欄位排序，確保同組元素相鄰
data.sort(key=lambda x: x[0])
# 依 key 分組，group 為迭代器，逐一取出同組的元素
for key, group in it.groupby(data, key=lambda x: x[0]):
    print(key, "->", [v for _, v in group])


# ---- functools ----
# reduce 將序列逐步合併為單一值
print(ft.reduce(lambda a, b: a * b, [1, 2, 3, 4]))   # 24 (1*2*3*4)

# lambda 匿名函式（相當於 PHP 的 fn() => ...）
add = lambda x, y: x + y
# partial 固定第一個參數為 10，產生新函式
add10 = ft.partial(add, 10)
print(add10(5))                                      # 15

# lru_cache 自動快取函式結果（記憶化），maxsize=None 表示不限快取數量
# lru_cache：昂貴的遞迴函式自動記憶化
# 裝飾器語法 @，將下方函式包裝為帶快取的版本
@ft.lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

# 因為有快取，fib(50) 不會重複計算，因此很快完成
print(fib(50))                                       # 即刻完成

# wraps 會把原函式的名稱、docstring 等資訊複製到 wrapper，寫裝飾器必備
# wraps：寫裝飾器的必備
def log_call(func):
    @ft.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"call {func.__name__}({args})")
        return func(*args, **kwargs)
    return wrapper

# 使用裝飾器 @log_call，等同 square = log_call(square)
@log_call
def square(x):
    # 函式的 docstring（說明文字），可用 __doc__ 取得
    """平方"""
    return x * x

print(square(5))
print(square.__name__, "-", square.__doc__)         # 保留原名稱與 docstring
