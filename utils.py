from datetime import datetime

def validate_date(date_text):
    # 驗證日期格式是否為 YYYY-MM-DD
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def validate_non_empty(text):
    # 驗證輸入是否為空白
    return bool(text.strip())

def print_tasks(tasks):
    # 美化任務列表輸出
    if not tasks:
        print("📭 目前沒有任務")
        return
    print("\nID | 標題 | 描述 | 截止日期 | 狀態")
    print("-" * 50)
    for t in tasks:
        status = "✅ 已完成" if t[4] == 1 else "⏳ 未完成"
        print(f"{t[0]} | {t[1]} | {t[2]} | {t[3]} | {status}")
