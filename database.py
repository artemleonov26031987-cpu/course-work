import sqlite3
from threading import Lock
from pathlib import Path


file_lock = Lock()


def save_tasks_txt():
    # Записываем все задачи во временный файл, затем заменяем копию.
    with file_lock:
        try:
            tasks = get_all_task()
            temp = Path('web_tasks.txt.tmp')
            with temp.open('w', encoding='utf-8') as file:
                for task in tasks:
                    line = f"{task['id']}. {task['task']} — {task['status']}"
                    if task['deadline']:
                        line += f" — {task['deadline']}"
                    file.write(line + "\n")
            temp.replace('web_tasks.txt')
        except OSError as error:
            print('Не удалось обновить web_tasks.txt:', error)


def init_db():
    # Создаём таблицу, если её ещё нет, и обновляем текстовую копию.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            status TEXT NOT NULL,
            deadline TEXT)
    """)
    columns=[row[1] for row in cursor.execute("PRAGMA table_info(tasks)")]
    if "deadline" not in columns:
        cursor.execute("ALTER TABLE tasks ADD COLUMN deadline TEXT")
    connection.commit()
    connection.close()
    save_tasks_txt()


def add_task(text, deadline=None):
    # Новая задача получает статус «не выполнена» и дедлайн, если он задан.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("INSERT INTO tasks(task, status, deadline) VALUES (?,?,?)", (text, "не выполнена", deadline))
    connection.commit()
    connection.close()
    save_tasks_txt()


def get_all_task(status=None, deadline=None):
    # Без фильтров возвращаем все задачи, с фильтром — по статусу и/или дедлайну.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    query="SELECT id,task,status,deadline FROM tasks"
    conditions=[]
    params=[]
    if status is not None:
        conditions.append("status=?")
        params.append(status)
    if deadline is not None:
        conditions.append("deadline=?")
        params.append(deadline)
    if conditions:
        query+=" WHERE "+" AND ".join(conditions)
    cursor.execute(query, params)
    rows=cursor.fetchall()
    connection.close()
    tasks=[]
    for row in rows:
        tasks.append({"id":row[0], "task":row[1], "status":row[2], "deadline":row[3]})
    return tasks
    


def delete_task(task_id):
    # Удаляем из базы одну запись по её ID.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    connection.commit()
    connection.close()
    save_tasks_txt()


def complete_task(task_id):
    # Меняем только статус задачи.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("UPDATE tasks SET status='выполнена' WHERE id=?", (task_id,))
    connection.commit()
    connection.close()
    save_tasks_txt()


def edit_task(text, task_id, deadline=None):
    # Меняем название и дедлайн, сохраняя ID и статус.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("UPDATE tasks SET task=?, deadline=? WHERE id=?", (text, deadline, task_id))
    connection.commit()
    connection.close()
    save_tasks_txt()


def get_id_task(task_id):
    # Возвращаем запись по ID или None, если её нет.
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id=?", (task_id,))
    row=cursor.fetchone()
    connection.close()
    return row
