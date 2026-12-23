# 逐一處理 0~9
for x in range(10):
    try:
        if x == 5:
            # x == 5 時主動拋出 ValueError
            raise ValueError("An error occurred at x = 5")
        elif x == 8:
            # 跳出迴圈；finally 仍會執行
            break
        print(f"Processing {x}")
    # 捕捉 ValueError 並繼續下一輪
    except ValueError as e:
        print(f"Caught an error: {e}")
    # 不論是否例外、是否 break，finally 都會執行
    finally:
        print(f"Cleaning up after processing {x}\n")