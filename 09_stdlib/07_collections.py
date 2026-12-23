"""
collections：常用的容器擴充

- Counter        計數器
- defaultdict    有預設值的 dict
- deque          雙端佇列（兩端 O(1) 操作）
- OrderedDict    保留插入順序（3.7+ 後 dict 本身已保留，較少用）
- namedtuple     具名 tuple（見 08_07）
- ChainMap       合併多個 dict 檢視
"""

# 匯入 Counter、defaultdict、deque、ChainMap
from collections import Counter, defaultdict, deque, ChainMap

# ---- Counter ----
# 以空白切分成單字 list，作為計數範例
words = "the quick brown fox jumps over the lazy dog the fox".split()
# Counter 統計每個元素出現次數
c = Counter(words)
print(c)                         # Counter({'the': 3, 'fox': 2, ...})
# most_common(n) 取出次數最多的前 n 名
print(c.most_common(3))          # 前三名
# 以 key 取次數，找不到時回傳 0
print(c["fox"])                  # 2
# update 增加計數（累加，不是覆寫）
c.update(["fox", "cat"])
print(c["fox"], c["cat"])        # 3 1


# ---- defaultdict ----
# defaultdict(list)：找不到 key 時自動建立空 list
groups = defaultdict(list)       # 找不到 key 時預設值是 []
# 依 team 分組，逐一加入 name
for name, team in [("Alice", "A"), ("Bob", "B"), ("Carol", "A")]:
    groups[team].append(name)
print(dict(groups))              # {'A': ['Alice', 'Carol'], 'B': ['Bob']}

# defaultdict(int)：找不到 key 時預設為 0，可直接 +=
count = defaultdict(int)
for ch in "banana":
    count[ch] += 1               # 不用先檢查 key
print(dict(count))


# ---- deque ----
# deque 雙端佇列，兩端操作都很快
d = deque([1, 2, 3])
# appendleft 從頭部插入
d.appendleft(0)                  # 頭部插入 O(1)
# append 從尾部插入
d.append(4)                      # 尾部插入
print(d)                         # deque([0, 1, 2, 3, 4])
# popleft 從頭部移除
d.popleft()
print(d)                         # deque([1, 2, 3, 4])

# 固定長度：可當 ring buffer / 最近 N 筆記錄
# maxlen 固定長度，超過會自動丟棄最舊的元素，適合當最近 N 筆記錄
recent = deque(maxlen=3)
for x in range(5):
    recent.append(x)
print(recent)                    # deque([2, 3, 4], maxlen=3)


# ---- ChainMap ----
# 兩組設定：預設值與使用者設定
defaults = {"theme": "light", "lang": "zh-TW"}
user     = {"theme": "dark"}
# ChainMap 依序查找，前面的 dict 優先，不複製資料
settings = ChainMap(user, defaults)      # user 優先
print(settings["theme"], settings["lang"])  # dark zh-TW
