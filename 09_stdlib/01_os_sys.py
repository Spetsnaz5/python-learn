"""
os / sys：作業系統與直譯器

os：
- os.getcwd() / os.chdir()
- os.environ：環境變數
- os.listdir(path)：列出目錄內容
- os.makedirs / os.remove / os.rename
- os.path.join / os.path.exists / os.path.splitext（較新 API 建議用 pathlib）

sys：
- sys.argv：命令列參數
- sys.version / sys.version_info
- sys.path：模組搜尋路徑
- sys.exit(code)：結束程式
- sys.stdin / sys.stdout / sys.stderr
"""

# 匯入標準函式庫：os（作業系統介面）、sys（直譯器資訊）
import os
import sys

# ---- os ----
# os.getcwd()：取得目前工作目錄
print("目前工作目錄:", os.getcwd())
# os.environ.get()：讀取環境變數（Windows 用 USERPROFILE，類 Unix 用 HOME）
print("使用者 HOME:", os.environ.get("USERPROFILE") or os.environ.get("HOME"))
# __file__ 為本檔路徑，abspath 轉絕對路徑，dirname 取所在資料夾
print("這個檔案所在資料夾:", os.path.dirname(os.path.abspath(__file__)))

# 列出目前目錄前 5 個項目
# os.listdir(".") 列出目錄項目（順序不保證），[:5] 取前 5 筆
for name in os.listdir(".")[:5]:
    print(" -", name)

# ---- sys ----
# sys.version 為完整版本字串，split()[0] 只取版本號
print("Python:", sys.version.split()[0])
# sys.platform 為作業系統代號（win32 / linux / darwin）
print("Platform:", sys.platform)
# sys.argv：命令列參數列表，第 0 個為腳本名稱
print("argv:", sys.argv)
# sys.path：模組搜尋路徑
print("前 3 個 sys.path:")
for p in sys.path[:3]:
    print(" *", p)
