"""
argparse：命令列參數解析


重點：
- add_argument：定義位置參數與選項參數
- parse_args(args)：可傳入列表；不傳則讀取真實 sys.argv
- 本範例一律傳入列表，方便在程式內測試，不讀取真實命令列、不等待輸入

常用參數：
- type=int：自動轉型
- default=...：預設值
- action="store_true"：布林旗標
- choices=[...]：限定可選值
"""

# 匯入 argparse
import argparse

# 建立解析器，prog 為程式名稱，description 顯示於 --help
parser = argparse.ArgumentParser(prog="greet", description="問候工具（範例）")
# 位置參數（必填，依順序傳入）
parser.add_argument("name", help="要問候的人名（位置參數）")
# 選項參數 -n / --times，type=int 自動轉為整數，default=1 為預設值
parser.add_argument("-n", "--times", type=int, default=1, help="重複次數")
# store_true 旗標：有出現即為 True，不需帶值
parser.add_argument("-u", "--upper", action="store_true", help="轉成大寫")
# choices 限定可選值，不符合會報錯
parser.add_argument("--level", choices=["low", "high"], default="low", help="等級")

# 模擬命令列：parse_args 接收列表，而非讀取 sys.argv
# parse_args 傳入列表模擬命令列輸入，方便測試
args = parser.parse_args(["Alice", "-n", "2", "--upper"])
# 取得解析結果，屬性名稱與參數名稱相同
print("name =", args.name)
print("times =", args.times, "（型別:", type(args.times).__name__ + "）")
print("upper =", args.upper)
print("level =", args.level, "（使用預設值）")

# 再模擬一組沒有選用參數的輸入
# 沒有提供選項時，使用 default 預設值
args2 = parser.parse_args(["Bob"])
print("第二組 name =", args2.name, "times =", args2.times, "upper =", args2.upper)

# 型別錯誤時 argparse 會呼叫 sys.exit；這裡用 try 攔截 SystemExit 示範
# 型別轉換失敗時 argparse 會印出錯誤並呼叫 sys.exit，這裡用 try/except 攔截示範
try:
    parser.parse_args(["Carol", "-n", "abc"])
except SystemExit as e:
    print("錯誤輸入觸發 SystemExit，代碼 =", e.code)
