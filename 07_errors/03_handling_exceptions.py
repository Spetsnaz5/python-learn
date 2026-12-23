# 重複詢問直到輸入合法
while True:
    try:
        # 讀取輸入並轉為 int
        num = int(input("請輸入一個整數："))
        # num 為 0 時拋出 ZeroDivisionError
        result = 10 / num
        # 計算成功，跳出迴圈
        break
    # 型別轉換失敗（例如輸入 abc）
    except ValueError:
        print("輸入不是有效的整數！")
    # 輸入 0 時會除以零
    except ZeroDivisionError:
        print("不能除以 0！")
    # 沒有輸入（例如 Ctrl+Z / Ctrl+D）
    except EOFError:
        print("沒有輸入，結束。")
        break  # 沒有輸入時跳出，避免無窮迴圈
    # 兜底捕捉其他例外
    except Exception as e:
        print("發生未知錯誤：", e)
    # finally 每次都會執行
    finally:
        print("本次嘗試結束（finally 每次都會執行）。")
