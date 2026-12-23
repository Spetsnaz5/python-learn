while True:
    try:
        num = int(input("請輸入一個整數："))
        result = 10 / num
        break
    except ValueError:
        print("輸入不是有效的整數！")
    except ZeroDivisionError:
        print("不能除以 0！")
    except EOFError:
        print("沒有輸入，結束。")
        break  # 沒有輸入時跳出，避免無窮迴圈
    except Exception as e:
        print("發生未知錯誤：", e)
    finally:
        print("本次嘗試結束（finally 每次都會執行）。")
