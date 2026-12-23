"""
yield from 委派生成器（Delegating Generator）

- yield from iterable：把工作委派給另一個可迭代物件，逐一產出其元素。
- 等同於 for x in iterable: yield x，但還能正確傳遞 send() 與子生成器的 return 值。
- 常用於拆分生成器、扁平化巢狀結構。
PHP 對照：PHP 7+ 也有 yield from，語法與語意幾乎相同。
"""

def chain_manual(*iterables):
    for it in iterables:
        for x in it:
            yield x


def chain_delegate(*iterables):
    for it in iterables:
        yield from it


print(list(chain_manual([1, 2], "ab", range(3))))    # [1, 2, 'a', 'b', 0, 1, 2]
print(list(chain_delegate([1, 2], "ab", range(3))))  # [1, 2, 'a', 'b', 0, 1, 2]


# 遞迴委派：扁平化任意深度的巢狀 list
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))            # [1, 2, 3, 4, 5]


# 子生成器的 return 值會成為 yield from 表達式的結果
def sub_task():
    yield "步驟 1"
    yield "步驟 2"
    return "子任務結果"

def main_task():
    result = yield from sub_task()
    yield f"主任務收到: {result}"

for msg in main_task():
    print(msg)
# 步驟 1
# 步驟 2
# 主任務收到: 子任務結果
