"""
pass：什麼事情都不做的「空敘述」。
用於語法上需要程式碼，但實際上尚未實作的情境，或作為佔位用。
類似：... (Ellipsis) 也常被當作佔位符使用。
"""

# while True:  # 忙等待示範（會一直執行，故註解掉）
#    pass  # 忙等待，直到按 Ctrl+C 中斷

# 空類別，只含 pass 佔位
class MyEmptyClass:
    pass

# 空函式，接收任意參數且不做事
def initlog(*args):
    pass   # 記得實作此函式