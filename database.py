import sqlite3


def init_db():
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            status TEXT NOT NULL)
    """)
    connection.commit()
    connection.close()


def add_task(text):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("INSERT INTO tasks(task, status) VALUES (?,?)", (text, "не выполнена"))
    connection.commit()
    connection.close()


def get_all_task(status=None):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    if status is None:
        cursor.execute("SELECT id,task,status FROM tasks")
        
    else:
        cursor.execute("SELECT id,task,status FROM tasks WHERE status=?", (status,)) 
    rows=cursor.fetchall()
    connection.close()
    tasks=[]
    for row in rows:
        tasks.append({"id":row[0], "task":row[1], "status":row[2]})
    return tasks
    


def delete_task(task_id):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    connection.commit()
    connection.close()


def complete_task(task_id):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("UPDATE tasks SET status='выполнена' WHERE id=?", (task_id,))
    connection.commit()
    connection.close()


def edit_task(task, task_id):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("UPDATE tasks SET task=? WHERE id=?", (task,task_id))
    connection.commit()
    connection.close()


def get_id_task(task_id):
    connection=sqlite3.connect("task.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id=?", (task_id,))
    row=cursor.fetchone()
    connection.close()
    return row
    