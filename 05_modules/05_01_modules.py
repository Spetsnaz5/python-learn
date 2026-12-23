# 匯入整個模組並重新命名
import my_math.my_math as mymath
# 匯入模組中的指定函式
from my_math.my_math import add

if __name__ == "__main__":
    #print(__name__)
    
    print(mymath.add(10, 30))

    print(mymath.sub(10, 30))

    print(add(100, 50))