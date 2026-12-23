# 檔案讀寫：open() 搭配 with 陳述式，離開區塊時自動關閉檔案
# 模式："w" 覆蓋寫入（清空原內容）、"a" 附加寫入、"r" 讀取
# 注意：本檔執行時會覆寫同目錄的 output.txt，僅供閱讀，請勿執行
# 覆蓋寫入
# "w" 模式：開啟時會清空檔案，原內容會被覆蓋
with open("output.txt", "w") as file:
    file.write("Hello, world!\n")
    file.write("This will overwrite existing content.")
    
# 附加寫入
# "a" 模式：從檔案結尾接續寫入，不刪除既有內容；寫入字串開頭的反斜線 n 代表換行
with open("output.txt", "a") as file:
    file.write("\nAdding a new line at the end.")
    
# 一次讀完整個檔案
# "r" 模式：唯讀開啟；read() 一次讀入整個檔案成字串
with open("output.txt", "r") as file:
    content = file.read()
    print(content)
    
# 逐行讀取
# 逐行讀取：檔案物件可直接迭代，每次取得一行（記憶體佔用較小）
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())