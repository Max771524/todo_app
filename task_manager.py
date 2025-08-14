import sqlite3
import csv
from database import DB_NAME

def add_task(title, description, due_date):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title, description, due_date) VALUES (?, ?, ?)",
                   (title, description, due_date))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def search_tasks(keyword=None, date=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if keyword:
        cursor.execute("SELECT * FROM tasks WHERE title LIKE ?", (f"%{keyword}%",))
    elif date:
        cursor.execute("SELECT * FROM tasks WHERE due_date = ?", (date,))
    else:
        conn.close()
        return []
    results = cursor.fetchall()
    conn.close()
    return results

def mark_task_completed(task_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def get_all_tasks():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()
    return rows

def export_tasks_to_csv(filename="tasks_report.csv"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Title", "Description", "Due Date", "Completed"])
        writer.writerows(rows)
    print(f"✅ 任務報表已輸出到 {filename}")