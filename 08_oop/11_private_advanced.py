"""
雙底線私有成員進階：示範私有方法的名稱改寫，以及如何（不建議地）從外部呼叫。
變數的名稱改寫基本概念見 08_06。
"""
class MyClass:
    def __init__(self):
        self.__private_var = 42

    # 私有方法：雙底線開頭，外部無法直接呼叫
    def __do_something(self): # 雙底線 __ 開頭的變數會被 Python 進行名稱改寫
        print("This is a private method.")

    def public_method(self):
        self.__do_something()

obj = MyClass()
obj.public_method()         # 正常呼叫，輸出: This is a private method.
# obj.__do_something()      # AttributeError: 'MyClass' object has no attribute '__do_something'
obj._MyClass__do_something() # 可用這種方式呼叫，但不建議