"""
for 迴圈：針對任一可迭代物件（list、tuple、dict、set、str、檔案、生成器 ...）走訪。

- 不同於 C 的 for，Python 的 for 沒有計數器；要計數請用 range()（見 02_03）或 enumerate()。
- 走訪過程中「修改」原集合容易出錯，建議改為走訪它的副本（如 list(x)、x.copy()），或用 list comprehension 產生新集合。
- List comprehension：[expr for x in iterable if cond] — 用來取代常見的「建立新列表」for 迴圈。
"""

# 走訪 list，逐一取出元素
words = ['cat', 'window', 'defenestrate']
for w in words:
    print(w, len(w))

# 圖的鄰接表：dict 的 key 為節點，value 為 (鄰居, 權重) 的 list
graph = {
    'A': [('B', 2), ('C', 5)],
    'B': [('A', 2), ('C', 6), ('D', 1)],
    'C': [('A', 5), ('B', 6), ('E', 2)],
    'D': [('B', 1), ('E', 4), ('F', 3)],
    'E': [('C', 2), ('D', 4), ('G', 1)],
    'F': [('D', 3), ('G', 7)],
    'G': [('E', 1), ('F', 7)]
}


# 走訪 dict 只會取得 key
print([node for node in graph])

# list comprehension：每個節點產生 [node, node, node]
print([[node] * 3 for node in graph])

# 巢狀 comprehension：產生 'A-A', 'A-B', ... 的二維結構
print([[node + '-' + node2 for node2 in graph] for node in graph])
