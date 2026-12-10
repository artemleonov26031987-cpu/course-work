TASKS="tasks.txt"
import os


def save_task(tasks):
    try:
        with open(TASKS, "w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task["text"]+";"+ task["status"]+"\n")
    except OSError:
        print("Не удалось сохранить файл")
      

def load_tasks():
    if not os.path.exists(TASKS):
        return []
    tasks=[]
    with open(TASKS, "r", encoding="utf-8") as file:
        for line in file:
            line=line.rstrip("\n")
            if ";" in line:
                text,status=line.split(";", 1)
                tasks.append({"text": text, "status":status})
    return tasks
tasks=load_tasks()
print("To-Do List") 


def get_menu_choice():
    while True:
        text=input("---МЕНЮ---\n1.Добавить задачу\n2.Показать все задачи\n3.Показать задачу по статусу\n4.Отметить выполненной\n5.Удалить задачу\n6.Изменить текст задачи\n7.Выйти\n").strip()
        if text=="":
            print("Пустая строка")
            continue
        try:
            num=int(text)
        except ValueError:
            print("Только числа 1-7")
            continue
        if not 1<=num<=7:
            print("Только числа 1-7")
            continue
        return num


def add_task():
    while True:
        add=input("Введите новую задачу(0 для выхода в меню): ").strip()
        if ";" in add:
            print("Символ ; недопустим")
            continue
        if add=="":
            print("Пустая строка")
            continue
        if add=="0":
            break
        if len(add)<=3:
            print("Введите больше 3-ёх символов")
            continue
        if len(add)>100:
            print("Разрешено не более 100 символов")
            continue
        
        tasks.append({"text":add,"status":"не выполнена"})
        print(f"Добавлена задача: {add}")
        return tasks


def show_task():
    if len(tasks)==0:
        print("Список задач пуст")
    else:
        i=1
        print("Задачи:")
        for task in tasks:
            print(f"{i}.{task['text']} - {task['status']}")
            i=i+1
    return


def show_by_status():
    print("---Выберете статус задачи---")
    while True:
        chisl=input("1-выполена/2-не выполнена/0-для выхода").strip()
        if chisl=="":
            print("Пустая строка")
            continue
        try:
            chislo=int(chisl)
        except ValueError:
            print("Только числа 1/2/0")
            continue
        if not 0<=chislo<=2:
            print("Только числа 1/2/0")
            continue
        if chislo==1:
            i=0
            for task in tasks:
                if task['status']=="выполнена":
                    print("-",task["text"])
                    i=i+1
            if i==0:
                print("Ничего не найдено")
        if chislo==2:
            i=0
            for task in tasks:
                if task['status']=="не выполнена":
                    print("-",task["text"])
                    i=i+1
            if i==0:
                print("Ничего не найдено")
        if chislo==0:
            break
            return


def complete(tasks):
    if len(tasks)==0:
        print("Список пуст")
        return
    show_task(tasks)
    num=ask_num()
    if num is None:
        return
    task=tasks[num-1]
    if task["status"]=="выполнена":
        print("Задача уже выполнена")
        return
    task["status"]="выполнена"
    save_task(tasks)
    print(f"Выполнена:{task['text']}")


def ask_num():
    while True:
        text=input("Введите номер (0-для отмены): ")
        if text=="":
            print("Пустая строка")
            continue
        try:
            num=int(text)
        except ValueError:
            print("Только числа")
        if num==0:
            return None
        if not 1<=num<=len(tasks):
            print("Нет такого числа")
            continue
        return num


def delete_task(tasks):
    if len(tasks)==0:
        print("Список пуст")
        return
    show_task(tasks)
    num=ask_num()
    if num is None:
        return
    while True:
        ans=input("Нужно удалять?\n1-Да / 2-Нет\n").strip()
        if ans=="":
            print("Пустая строка")
            continue
        try:
            answer=int(ans)
        except ValueError:
            print("Только числа 1 или 2")
            continue
        if answer not in (1,2):
            print("Только числа 1 или 2")
            continue
        if answer==2:
            print("Отменено")
            return
        if answer==1:
            deleted=tasks.pop(num-1)
            print("Удален: ", deleted["text"])
            return


def rename(tasks):
    if len(tasks)==0:
        print("Список пуст")
        return
    show_task(tasks)
    num=ask_num()
    if num is None:
        return
    name=ask_name()
    if name is None:
        return
    tasks[num-1]['text']=name
    print("Изменено:", name)



def ask_name():
    while True:
        t=input("Название(0-для отмены): ").strip()
        if t=="":
            print("Пустая строка")
            continue
        if t=="0":
            return None
        return t