"""
關鍵字參數（Keyword Arguments）

- 呼叫函式時，可以使用位置參數（Positional Arguments）或關鍵字參數（Keyword Arguments）傳遞資料。
- 位置參數依照函式定義時的參數順序傳入。
- 關鍵字參數使用「參數名稱=值」的方式指定，因此不需要按照參數定義順序傳入。
- 位置參數必須放在關鍵字參數之前，不能放在關鍵字參數之後。
- 同一個參數不能同時透過位置與關鍵字方式重複指定，否則會產生 TypeError。
- 呼叫函式時，未指定的參數若有預設值，就會使用預設值。
"""

# 定義函式：voltage 為必要參數，其餘參數皆有預設值
def parrot(voltage, state='B', action='C', type='D'):
    # 印出四個參數的值
    print(voltage, state, action, type)

# 以下示範各種呼叫方式（位置參數與關鍵字參數的組合）

# 只傳入 1 個位置參數，其餘使用預設值
parrot('A')

# 使用關鍵字參數指定 voltage，其餘使用預設值
parrot(voltage='AA')

# 使用關鍵字參數指定 voltage 與 action，其餘使用預設值
parrot(voltage='AA', action='CC')

# 關鍵字參數不需要按照函式定義的順序排列
parrot(action='CC', voltage='AA')

# 傳入 2 個位置參數，依序指定 voltage 與 state
parrot('AAA', 'BBB')

# 混合使用位置參數與關鍵字參數
parrot('AA', state='BB')