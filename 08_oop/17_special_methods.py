"""
特殊方法（Dunder / Magic Methods）

- __str__：print() 與 str() 使用的「給人看」字串。
- __repr__：repr() 使用的「給開發者看」字串（容器內的元素也用它）。
- __len__：讓 len(obj) 可用。
- __getitem__：讓 obj[i] 可用，也讓物件可被 for 迭代。
- __lt__：小於比較，讓 sorted() / min() / max() 能比較物件。
"""

# 自訂 Book 類別
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"《{self.title}》({self.pages} 頁)"

    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"

    def __lt__(self, other):          # 定義「<」的規則：依頁數比較
        return self.pages < other.pages


# 建立 Book 實例並測試 __str__ / __repr__ / __lt__
b = Book("Python 入門", 320)
print(b)                              # 《Python 入門》(320 頁)  ← 呼叫 __str__
print(repr(b))                        # Book('Python 入門', 320) ← 呼叫 __repr__
print([b])                            # [Book('Python 入門', 320)] ← 容器內用 __repr__

books = [Book("A", 500), Book("B", 120), Book("C", 300)]
print([x.title for x in sorted(books)])   # ['B', 'C', 'A']  依頁數由小到大
print(min(books).title, max(books).title) # B A


# 自訂 Playlist 類別：支援 len() 與索引
class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]     # 支援整數索引、負數索引與切片


# 建立 Playlist 實例並測試 len 與索引
p = Playlist("晴天", "七里香", "稻香")
print(len(p))                         # 3
print(p[0], p[-1])                    # 晴天 稻香
print(p[1:])                          # ['七里香', '稻香']

# 因為有 __getitem__，for 迭代會不斷呼叫 p[0]、p[1]… 直到 IndexError 為止
for song in p:
    print("播放:", song)
