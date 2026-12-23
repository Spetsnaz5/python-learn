# 使用 raise 主動拋出例外（PHP 對應語法為 throw）
try:
    raise NameError('HiThere')  # 主動拋出 NameError，訊息為 'HiThere'
except NameError:
    print('An exception flew by!')  # 被 except 捕捉後執行這裡
