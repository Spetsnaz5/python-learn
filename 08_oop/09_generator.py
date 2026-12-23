def countdown(n):
    while n > 0:
        yield n
        n -= 1

for i in countdown(3):
    print(i)

# ---- 產生器運算式（generator expression）：語法像 list comprehension，但用 () ----
squares = (x * x for x in range(5))
print(next(squares))  # 0
print(list(squares))  # [1, 4, 9, 16]

# ---- send()：把值傳回產生器內部 ----
def accumulator():
    total = 0
    while True:
        value = yield total   # yield 會把 total 送出，並等待 send 的值
        total += value

acc = accumulator()
next(acc)                     # 先啟動到第一個 yield
print(acc.send(10))           # 10
print(acc.send(5))            # 15
