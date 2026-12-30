"""
預設參數值（Default Argument Values）

- 定義函式時，可以替參數指定預設值，呼叫函式時可省略該參數。
- 若呼叫時有傳入對應引數，則會使用傳入的值覆蓋預設值。
- 預設參數必須放在沒有預設值的參數之後。
- 可以只傳入必要引數，也可以依序傳入部分或全部選擇性引數。
- 預設參數適合用於讓函式提供常用的預設行為，同時保留彈性。
"""

# 預設參數：retries 與 reminder 都有預設值，呼叫時可以省略
def ask_ok(prompt, retries=4, reminder='Please try again!'):
    # 無限迴圈，直到使用者輸入有效回答或重試次數用完
    while True:
        reply = input(prompt)
        if reply in {'y', 'ye', 'yes'}:
            return True
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        # 每次輸入不合法，就減少一次重試次數
        retries = retries - 1
        if retries < 0:
            # 重試次數用完仍無有效回答，拋出例外
            raise ValueError('invalid user response')
        print(reminder)

# 只傳入必要引數，retries 與 reminder 使用預設值
ask_ok('Do you really want to quit?')

# 傳入必要引數與一個選擇性引數，覆蓋 retries 的預設值
ask_ok('OK to overwrite the file?', 2)

# 傳入所有引數，分別覆蓋 retries 與 reminder 的預設值
ask_ok('OK to overwrite the file?', 2, 'Come on, only yes or no!')