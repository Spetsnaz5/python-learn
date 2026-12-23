# 特殊參數
"""
| 符號  | 用途            |
| --- | ------------- |
| `/` | 前方參數只能位置傳參    |
| `*` | 後方參數只能關鍵字傳參   |
| 無   | 可同時接受位置與關鍵字傳參 |
"""
# `/` 之前的參數 a、b 僅能以位置傳入（Python 3.8+，PHP 無此語法）
def greet(name, /):
    print(f"Hello {name}")

# greet("Alice")     #✅ 正確
# greet(name="Bob")  #❌ TypeError: 位置參數不能用關鍵字傳入（got some positional-only arguments）


# `*` 之後的參數 name 僅能以關鍵字傳入（PHP 8 具名參數可類似使用）
def greet2(*, name):
    print(f"Hello {name}")

# greet2(name="Alice") #✅ 正確
# greet2("Bob")        #❌ TypeError: 關鍵字參數不能用位置傳入（takes 0 positional arguments）

# 同時示範 `/`、`*`：a、b 只能位置傳入，e、f 只能關鍵字傳入，c、d 兩者皆可
def func(a, b, /, c, d=1, *, e, f=2):
    print(a, b, c, d, e, f)

# func(1, 2, 3, d=4, e=5, f=6)  #✅ 正確
# func(a=1, b=2, c=3, e=5)      #❌ TypeError: a、b 只能用位置傳入（positional-only）
# func(1, 2, 3, 4, 5, 6)         #❌ TypeError: 位置參數太多（e 必須用關鍵字傳入）
