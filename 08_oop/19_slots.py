"""
__slots__ 用途與限制

- 一般實例會有 __dict__ 存放屬性：彈性高，但每個實例額外佔記憶體。
- __slots__ = ("x", "y") 宣告固定的屬性名稱，實例不再建立 __dict__，省記憶體。
- 限制：
  1) 不能動態新增 slots 以外的屬性（AttributeError）。
  2) 子類若沒有宣告 __slots__，仍會有 __dict__，省記憶體的效果會打折。
  3) slots 名稱不能與類別變數同名（定義類別時就 ValueError）。
  4) 預設不支援弱參考 weakref；需要時要自行加入 "__weakref__"。
"""

import sys


# 一般類別：實例有 __dict__ 存放屬性
class PointDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# 使用 __slots__ 固定屬性名稱，省去 __dict__ 的記憶體
class PointSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


p1 = PointDict(1, 2)
p2 = PointSlots(1, 2)

print("一般類別有 __dict__:", hasattr(p1, "__dict__"))     # True
print("slots 類別有 __dict__:", hasattr(p2, "__dict__"))   # False
print(p2.x, p2.y)                                          # 1 2

try:
    p2.z = 3                          # ❌ z 不在 __slots__ 內
except AttributeError as e:
    print("無法新增屬性:", e)

# 粗略比較記憶體（實際數字依 Python 版本而異，只比較大小關係）
dict_total = sys.getsizeof(p1) + sys.getsizeof(p1.__dict__)
print("slots 較省記憶體:", sys.getsizeof(p2) < dict_total)   # True


# 子類別沒有宣告 __slots__，因此仍會有 __dict__
class Sub(PointSlots):                # 子類沒有宣告 __slots__
    pass

s = Sub(3, 4)
s.z = 5                               # 子類仍有 __dict__，可以新增 z
print("子類可新增屬性:", s.z)          # 5


try:
    class Bad:
        __slots__ = ("x",)
        x = 0                         # 與 slots 同名的類別變數
except ValueError as e:
    print("名稱衝突:", e)
