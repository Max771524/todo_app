from database import init_db
from task_manager import add_task, delete_task, search_tasks, mark_task_completed, get_all_tasks, export_tasks_to_csv
from utils import validate_date, validate_non_empty, print_tasks

def main():
    init_db()

    while True:
        print("\n===== 待辦事項系統 =====")
        print("1. 新增任務")
        print("2. 刪除任務")
        print("3. 搜尋任務")
        print("4. 標記任務完成")
        print("5. 查看所有任務")
        print("6. 匯出任務報表 (.csv)")
        print("0. 離開")

        choice = input("請選擇功能： ")

        if choice == "1":
            title = input("輸入任務標題： ")
            if not validate_non_empty(title):
                print("❌ 標題不能為空！")
                continue

            desc = input("輸入任務描述： ")
            due_date = input("輸入截止日期 (YYYY-MM-DD)： ")
            if not validate_date(due_date):
                print("❌ 日期格式錯誤，請用 YYYY-MM-DD")
                continue

            add_task(title, desc, due_date)
            print("✅ 任務新增成功！")

        elif choice == "2":
            try:
                task_id = int(input("輸入要刪除的任務 ID： "))
                delete_task(task_id)
                print("✅ 任務刪除成功！")
            except ValueError:
                print("❌ ID 必須是數字")

        elif choice == "3":
            mode = input("搜尋方式 (1=標題, 2=日期)： ")
            if mode == "1":
                keyword = input("輸入關鍵字： ")
                results = search_tasks(keyword=keyword)
            elif mode == "2":
                date = input("輸入日期 (YYYY-MM-DD)： ")
                if not validate_date(date):
                    print("❌ 日期格式錯誤")
                    continue
                results = search_tasks(date=date)
            else:
                print("❌ 輸入錯誤")
                continue
            print_tasks(results)

        elif choice == "4":
            try:
                task_id = int(input("輸入要標記完成的任務 ID： "))
                mark_task_completed(task_id)
                print("✅ 任務已標記為完成！")
            except ValueError:
                print("❌ ID 必須是數字")

        elif choice == "5":
            tasks = get_all_tasks()
            print_tasks(tasks)

        elif choice == "6":
            export_tasks_to_csv()

        elif choice == "0":
            print("👋 再見！")
            break
        else:
            print("❌ 輸入錯誤，請重新選擇")

if __name__ == "__main__":
    main()
