"""
定義函式：def name(params): ...

- 第一行可以放 docstring（使用三雙引號），用來描述函式。
- 函式得到的參數採「傳物件參考」（pass by object reference）。
- 沒有 return 或僅寫 return 的函式會回傳 None。
- 函式是「第一類物件」（first-class object），可以被賦值給變數、當參數傳遞、或放進容器。
"""

def fib(n):    # 寫出小於 n 的費波那契數列
    """
    印出小於 n 的費波那契數列。
    """
    # a 為目前項、b 為下一項，初始為 0 與 1
    a, b = 0, 1
    while a < n:
        # 印出目前項；end=' ' 讓數字以空白分隔而不換行
        print(a, end=' ')
        # 同時更新：a 變為 b，b 變為 a+b（Python 的 tuple 賦值，PHP 需借助暫存變數）
        a, b = b, a+b
    print()

# 以下為範例：呼叫上方的 fib，列出 2000 以內的費波那契數
# 現在呼叫剛才定義的函式：
fib(2000)


# 回傳傳入的參數本身
def fib2(t):
    return t

# 迴圈 5 次，示範函式回傳 tuple 並以解包接收
for i in range(5):
    # 回傳 (i, i**2) 後直接解包成 x, y
    x, y = fib2((i, i**2))
    print(x, y)
    
