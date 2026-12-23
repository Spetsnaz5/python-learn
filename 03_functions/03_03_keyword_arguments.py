# 關鍵字參數
def parrot(voltage, state='B', action='C', type='D'):
    print(voltage, state, action, type)
    
parrot('A')                         # 1 個位置參數
parrot(voltage='AA')                # 1 個關鍵字參數
parrot(voltage='AA', action='CC')   # 2 個關鍵字參數
parrot(action='CC', voltage='AA')   # 2 個關鍵字參數
parrot('AAA', 'BBB')                # 3 個位置參數
parrot('AA', state='BB')            # 1 個位置參數、1 個關鍵字參數