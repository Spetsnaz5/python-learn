"""
copy 與 deepcopy：淺拷貝與深拷貝的差異
| 操作                       | 說明                                                   |
| -------------------------- | ------------------------------------------------------ |
| `b = a`                    | 不是複製，只是多一個名字指向同一個物件                 |
| `copy.copy(x)` / `x.copy()`| 淺拷貝：外層是新物件，內層巢狀物件仍是共用的           |
| `copy.deepcopy(x)`         | 深拷貝：連巢狀物件一起複製，兩邊完全獨立               |

記憶口訣：淺拷貝只複製「第一層」；只要內層有 list / dict / 物件，就會被兩邊共用。


執行結果（與下方 print 對應）：
```
[1, [2, 3], 4]
True
[1, [2, 3], 4]
[1, [2, 3], 4, 5]
[1, [2, 3, 99], 4]
True
{'name': 'Alice', 'tags': ['x', 'y']}
{'name': 'Alice', 'tags': ['x', 'y', 'z']}
False
['x', 'y', 'w']
```
"""

# 匯入標準函式庫 copy，提供 copy() 與 deepcopy()
import copy

# 1) 指派（=）不是複製，a 與 b 指向同一個 list
# 建立巢狀 list 示範複製行為
a = [1, [2, 3]]
# 指派只是新增一個名字指向同一物件
b = a
b.append(4)
print(a)           # [1, [2, 3], 4]
print(a is b)      # True

# 2) 淺拷貝：外層是新 list，但內層的 [2, 3] 仍是共用的
# 淺拷貝：只複製外層
shallow = copy.copy(a)
shallow.append(5)
print(a)           # [1, [2, 3], 4]     外層互不影響
print(shallow)     # [1, [2, 3], 4, 5]
shallow[1].append(99)
print(a)           # [1, [2, 3, 99], 4] 內層被影響了！
print(shallow[1] is a[1])  # True

# 深拷貝：遞迴複製所有巢狀物件
# 3) 深拷貝：巢狀結構也一起複製，完全獨立
original = {"name": "Alice", "tags": ["x", "y"]}
deep = copy.deepcopy(original)
deep["tags"].append("z")
print(original)                    # {'name': 'Alice', 'tags': ['x', 'y']}
print(deep)                        # {'name': 'Alice', 'tags': ['x', 'y', 'z']}
print(original["tags"] is deep["tags"])  # False

# dict.copy() 與 copy.copy 一樣是淺拷貝
# 4) 字典的 .copy() 同樣是淺拷貝
s = original.copy()
s["tags"].append("w")
print(original["tags"])            # ['x', 'y', 'w']
