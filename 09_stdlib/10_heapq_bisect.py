"""
heapq / bisect：堆積與二分搜尋

heapq（最小堆積，PHP 可類比 SplMinHeap）：
- heapq.heappush(heap, x)：加入元素，維持堆積性質
- heapq.heappop(heap)：取出最小元素
- heapq.nlargest(n, iterable)：取前 n 大元素

bisect（有序列表的二分搜尋，PHP 可類比 array_search 但時間複雜度 O(log n)）：
- bisect.bisect_left(a, x)：x 應插入的最左位置
- bisect.insort(a, x)：有序插入 x，保持 a 有序
"""

# 匯入 bisect（二分搜尋）與 heapq（堆積）
import bisect
import heapq

# ---- heapq ----
# 堆積列是普通 list，heapq 負責維持堆積性質
# 建立空 list 作為堆積，heapq 函式會直接在 list 上維持堆積結構
heap = []
# 依序加入多個數字
for n in [5, 1, 8, 3, 9, 2]:
    # heappush 加入元素並維持堆積性質
    heapq.heappush(heap, n)

print("堆積列（內部結構，不一定完全排序）:", heap)
print("heap[0] 永遠是最小值:", heap[0])

# 依序 pop 會得到由小到大的結果
# heappop 取出最小元素，連續呼叫 3 次
popped = [heapq.heappop(heap) for _ in range(3)]
print("連續 heappop 3 次:", popped)
print("剩餘堆積列:", heap)

# nlargest：不需排序整份資料即可取前 n 大
scores = [70, 95, 60, 88, 91]
# nlargest 取前 n 大，不需完整排序
print("前 3 高分:", heapq.nlargest(3, scores))

# ---- bisect ----
# 使用前提：list 必須已排序
# 已排序的 list，bisect 才能正確運作
sorted_list = [10, 20, 30, 40, 50]

# bisect_left：若 x 已存在，回傳其最左邊的位置
# bisect_left 回傳 30 的最左位置（索引 2）
print("bisect_left(sorted_list, 30) =", bisect.bisect_left(sorted_list, 30))
# 若 x 不存在，回傳應插入的位置
# 35 不在列表中，回傳它應插入的位置（索引 3）
print("bisect_left(sorted_list, 35) =", bisect.bisect_left(sorted_list, 35))

# insort：有序插入，列表保持有序
# insort 二分找到位置後插入，保持有序
bisect.insort(sorted_list, 35)
print("insort 35 後:", sorted_list)
