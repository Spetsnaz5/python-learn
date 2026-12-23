# 預設參數值
# 預設參數：retries 與 reminder 有預設值，呼叫時可省略
def ask_ok(prompt, retries=4, reminder='Please try again!'):
    # 無限迴圈，直到使用者輸入有效回答或次數用完
    while True:
        reply = input(prompt)
        if reply in {'y', 'ye', 'yes'}:
            return True
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        # 每次輸入不合法就減少一次重試次數
        retries = retries - 1
        if retries < 0:
            # 次數用完仍無有效回答，拋出例外
            raise ValueError('invalid user response')
        print(reminder)

# 只給必要引數，其餘使用預設值
# 只給必要引數
ask_ok('Do you really want to quit?')
# 給予一個選擇性引數，覆寫 retries
# 給予一個選擇性引數
ask_ok('OK to overwrite the file?', 2)
# 給予所有引數，覆寫 retries 與 reminder
# 給予所有引數
ask_ok('OK to overwrite the file?', 2, 'Come on, only yes or no!')
