# unittest 基礎測試：Python 內建的單元測試框架（PHP 對應為 PHPUnit）
import unittest

def 除法(a, b):
    """被測試的函式：除以 b，b 為 0 時拋出 ZeroDivisionError"""
    return a / b

class 除法測試(unittest.TestCase):
    """每個 test_ 開頭的方法都是一個測試案例"""

    def test_正常除法(self):
        # assertEqual：檢查實際值與預期值相等（PHP 對應 assertEquals）
        self.assertEqual(除法(10, 2), 5)

    def test_除以零會拋出例外(self):
        # assertRaises：檢查程式碼是否拋出指定例外（PHP 對應 expectException）
        with self.assertRaises(ZeroDivisionError):
            除法(1, 0)

# exit=False：測試結束後不直接結束整個程式，方便之後繼續執行其他程式碼
# verbosity=2：列出每個測試的名稱與結果
if __name__ == "__main__":
    unittest.main(verbosity=2, exit=False)
