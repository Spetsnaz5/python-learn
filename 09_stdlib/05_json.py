"""
json：JSON 序列化 / 反序列化

json.dumps(obj)       物件 -> 字串
json.loads(s)         字串 -> 物件
json.dump(obj, fp)    物件 -> 檔案
json.load(fp)         檔案 -> 物件

常用參數：
    indent=2           美化輸出
    ensure_ascii=False 保留中文（不要轉成 \\uXXXX）
    sort_keys=True     鍵名排序
    default=func       自訂不支援型別的轉換方式
"""

# 匯入 json 模組
import json
from pathlib import Path
from datetime import datetime

# 準備一個 Python 字典（dict），對應 PHP 的關聯陣列 array("name" => ...)
data = {
    "name": "Alice",
    "age": 30,
    "skills": ["Python", "SQL"],
    "active": True,
    "score": None,
}

# json.dumps 將物件序列化為字串，indent=2 美化、ensure_ascii=False 保留中文
# 物件 -> 字串
# 上一行的 dumps 結果即為 JSON 字串
s = json.dumps(data, indent=2, ensure_ascii=False)
print(s)

# json.loads 將 JSON 字串解析為 Python 物件
# 字串 -> 物件
obj = json.loads(s)
print(obj["skills"])

# 將 JSON 寫入檔案再讀回
# 物件 -> 檔案 / 檔案 -> 物件
# with_name 取得同資料夾下的新檔名，建立暫存檔
tmp = Path(__file__).with_name("_demo.json")
tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
loaded = json.loads(tmp.read_text(encoding="utf-8"))
print("檔案讀回:", loaded["name"])
# unlink() 刪除示範用暫存檔
tmp.unlink()

# JSON 不支援 datetime，需傳入 default 函式轉換
# 處理 JSON 不支援的型別：datetime
# default 回呼：遇到無法序列化的物件時被呼叫，這裡把 datetime 轉為 ISO 字串
def json_default(o):
    if isinstance(o, datetime):
        return o.isoformat()
    raise TypeError(f"Type {type(o)} not serializable")

# 傳入 default=json_default 後，datetime 會正確輸出
print(json.dumps({"now": datetime.now()}, default=json_default))
