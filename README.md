# Python + SQLite Todo CLI

一個使用 **Python + SQLite** 的命令列待辦事項系統（可在 PyCharm 執行）。  

## 功能
-  新增任務（標題、描述、截止日期）
-  刪除任務
-  搜尋任務（依 **標題關鍵字** 或 **日期 YYYY-MM-DD**）
-  標記任務完成
-  查看所有任務（含完成狀態）
-  匯出報表（CSV）
-  錯誤處理（防空白標題與日期格式驗證）

## 技術
- Python 3.9+
- SQLite（內建 `sqlite3`）

## 專案結構
todo_app/
├─ database.py # 資料庫初始化
├─ task_manager.py # 資料讀寫與操作
├─ utils.py # 驗證與輸出美化
└─ main.py # CLI 主程式與選單