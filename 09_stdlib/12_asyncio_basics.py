"""
asyncio：非同步基礎

Python 內建 asyncio，用 async/await 寫出「等待 I/O 時可切換工作」的程式。

重點：
- async def：定義協程函式，呼叫後回傳協程物件，需 await 或交給事件迴圈執行
- await：等待另一個協程或 awaitable 完成
- asyncio.run(main())：建立事件迴圈並執行主協程（程式入口）
- asyncio.sleep(秒)：非阻塞的等待，用來模擬 I/O
- asyncio.gather(...)：併發執行多個協程，結果依傳入順序回傳
"""

# 匯入 asyncio 非同步框架
import asyncio


# async def 定義協程函式，呼叫時不會立即執行，需 await 或交給事件迴圈
async def fetch(name, delay):
    """模擬一個耗時 I/O 操作（例如網路請求）。"""
    print(f"開始 {name}（預計 {delay} 秒）")
    # sleep 為非阻塞等待，等待期間事件迴圈可去執行其他協程
    await asyncio.sleep(delay)  # 非阻塞等待，期間可執行其他協程
    print(f"完成 {name}")
    return f"{name} 的結果"


# main 協程：示範依序 await（一個做完才做下一個）
async def main():
    # 單一 await：依序執行
    # await 等待協程完成並取得回傳值，此處依序執行約 0.1 秒
    r1 = await fetch("任務A", 0.1)
    print("單一 await 回傳:", r1)

    # gather 併發執行多個協程，總耗時約為最長那個（0.3 秒），而非加總
    # gather：併發執行，總耗時約為最長那一個，而不是加總
    # 回傳結果列表的順序與傳入順序相同，與完成先後無關
    results = await asyncio.gather(
        fetch("任務B", 0.3),
        fetch("任務C", 0.1),
        fetch("任務D", 0.2),
    )
    print("gather 回傳（依傳入順序）:", results)


# asyncio.run 建立事件迴圈並執行 main()，是程式的進入點
asyncio.run(main())
