# 匯入整個模組並重新命名
import my_math.my_math as mymath
# 匯入模組中的指定函式
from my_math.my_math import add

# 只有直接執行本檔時才會進入此區塊；被 import 時不會執行
if __name__ == "__main__":
    #print(__name__)
    
    # 透過模組別名 mymath 呼叫 add
    print(mymath.add(10, 30))

    # 呼叫模組內的 sub 函式
    print(mymath.sub(10, 30))

    # 直接使用 from ... import 匯入的 add，不需模組前綴
    print(add(100, 50))