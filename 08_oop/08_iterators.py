# 自訂迭代器：實作 __iter__ 與 __next__
class CountUpTo:
    # 建構子：記錄上限與目前計數
    def __init__(self, max):
        self.max = max
        self.current = 1

    def __iter__(self):  # 取得迭代器
        return self

    def __next__(self):  # 回傳下一個值
        if self.current > self.max:
            raise StopIteration
        else:
            num = self.current
            self.current += 1
            return num

# 使用
# 迭代器用法：for 迭代會自動呼叫 __iter__ 與 __next__
for number in CountUpTo(5):
    print(number)