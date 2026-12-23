"""
argparse：命令列參數解析

PHP 對照：類似 getopt()，但 argparse 會自動產生 --help 與型別檢查。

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

import argparse

parser = argparse.ArgumentParser(prog="greet", description="問候工具（範例）")
parser.add_argument("name", help="要問候的人名（位置參數）")
parser.add_argument("-n", "--times", type=int, default=1, help="重複次數")
parser.add_argument("-u", "--upper", action="store_true", help="轉成大寫")
parser.add_argument("--level", choices=["low", "high"], default="low", help="等級")

# 模擬命令列：parse_args 接收列表，而非讀取 sys.argv
args = parser.parse_args(["Alice", "-n", "2", "--upper"])
print("name =", args.name)
print("times =", args.times, "（型別:", type(args.times).__name__ + "）")
print("upper =", args.upper)
print("level =", args.level, "（使用預設值）")

# 再模擬一組沒有選用參數的輸入
args2 = parser.parse_args(["Bob"])
print("第二組 name =", args2.name, "times =", args2.times, "upper =", args2.upper)

# 型別錯誤時 argparse 會呼叫 sys.exit；這裡用 try 攔截 SystemExit 示範
try:
    parser.parse_args(["Carol", "-n", "abc"])
except SystemExit as e:
    print("錯誤輸入觸發 SystemExit，代碼 =", e.code)
