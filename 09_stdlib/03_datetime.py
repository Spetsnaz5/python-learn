"""
datetime：日期與時間

- date：只有日期
- time：只有時間
- datetime：日期 + 時間
- timedelta：時間差
- timezone：時區（Python 3.9+ 也可用 zoneinfo）

格式化：
    strftime("%Y-%m-%d %H:%M:%S")   物件 -> 字串
    strptime(s, "%Y-%m-%d")         字串 -> 物件
    isoformat() / fromisoformat()   ISO 8601
"""

# 匯入 date（日期）、datetime（日期+時間）、timedelta（時間差）、timezone（時區）
from datetime import date, datetime, timedelta, timezone

# 當下時間
# datetime.now() 取得本地目前時間
now = datetime.now()
# date.today() 取得今天日期（不含時間）
today = date.today()
print("now   =", now)
print("today =", today)

# 建立指定時間
# 建立指定的日期時間物件（年、月、日、時、分）
d = datetime(2027, 1, 1, 8, 30)
print("元旦早上:", d)

# 格式化與解析
# strftime：物件轉字串，格式碼與 PHP date() 類似（%Y 對應 Y，%m 對應 m）
print("格式化:", now.strftime("%Y/%m/%d %H:%M:%S"))
# strptime：字串依格式解析為 datetime 物件
parsed = datetime.strptime("2025-04-23 12:00", "%Y-%m-%d %H:%M")
print("解析:", parsed)

# timedelta 運算
# 日期加減用 timedelta
print("三天後:", today + timedelta(days=3))
# 兩個日期相減得到 timedelta，.days 取天數差
print("距離 2027 元旦:", (d.date() - today).days, "天")

# 時區（UTC 與本地）
# timezone.utc 為 UTC 時區，帶入 now() 得到 UTC 時間
utc_now = datetime.now(timezone.utc)
# isoformat(timespec="seconds") 輸出 ISO 8601 格式且只到秒
print("UTC:", utc_now.isoformat(timespec="seconds"))
