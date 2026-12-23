"""
pathlib：物件導向的路徑操作（推薦取代 os.path）

常用：
    Path.cwd() / Path.home()
    p = Path("a/b/c.txt")
    p.parent / p.name / p.stem / p.suffix
    p.exists() / p.is_file() / p.is_dir()
    p.read_text(encoding=...) / p.write_text(...)
    p.iterdir() / p.glob("*.py") / p.rglob("*.py")
    p.mkdir(parents=True, exist_ok=True)
    p / "sub" / "file.txt"    # 使用 / 運算子組合路徑
"""

# 從 pathlib 匯入 Path 類別
from pathlib import Path

# Path(__file__) 為本檔路徑，resolve() 轉為絕對路徑，parent 取所在資料夾
here = Path(__file__).resolve().parent
# Path.name 取檔名（含副檔名）
print("目前檔案:", Path(__file__).name)
print("所在目錄:", here)

# 用 / 運算子組合路徑，跨平台自動處理分隔符
# 組合路徑（跨平台，不用管 / \）
target = here / "demo_output" / "hello.txt"
# mkdir(parents=True) 連同上層一併建立，exist_ok=True 已存在不報錯
target.parent.mkdir(parents=True, exist_ok=True)
# write_text 寫入字串（自動開檔、寫入、關檔）
target.write_text("hello pathlib", encoding="utf-8")

print("已寫入:", target)
# read_text 讀取整個檔案為字串
print("檔案內容:", target.read_text(encoding="utf-8"))
print("父資料夾:", target.parent)
# suffix 為副檔名（含點，如 .txt），stem 為不含副檔名的檔名
print("副檔名:", target.suffix, "| 無副檔名:", target.stem)

# 列出 09_stdlib 下所有 .py
# glob 以萬用字元列出符合的項目（不遞迴）
for py in here.glob("*.py"):
    print(" -", py.name)

# 清理示範檔案
# unlink() 刪除檔案
target.unlink()
# rmdir() 刪除空資料夾
target.parent.rmdir()
