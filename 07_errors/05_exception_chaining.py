# 嘗試開啟資料庫檔；檔案不存在時會拋出 OSError
try:
    # 失敗時會拋出 OSError（FileNotFoundError 為其子類）
    open("database.sqlite")
except OSError as e:
    # raise ... from e：明確指定原因，traceback 會顯示兩個例外的因果關係
    raise RuntimeError("unable to handle error") from e
