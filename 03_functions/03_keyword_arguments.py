# 關鍵字參數
# 參數可用位置或關鍵字傳入；state、action、type 有預設值
def parrot(voltage, state='B', action='C', type='D'):
    # 印出四個參數的值
    print(voltage, state, action, type)
    
# 以下示範各種呼叫方式（位置參數與關鍵字參數的組合）
parrot('A')                         # 1 個位置參數
parrot(voltage='AA')                # 1 個關鍵字參數
parrot(voltage='AA', action='CC')   # 2 個關鍵字參數
parrot(action='CC', voltage='AA')   # 2 個關鍵字參數
parrot('AAA', 'BBB')                # 3 個位置參數
parrot('AA', state='BB')            # 1 個位置參數、1 個關鍵字參數