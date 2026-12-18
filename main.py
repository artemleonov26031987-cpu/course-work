from function import get_menu_choice, add_task, save_task, show_by_status, complete, delete_task, rename, show_task, load_tasks
tasks=load_tasks()
while True:
    choice=get_menu_choice()
    if choice==1:
        add_task()
        save_task()
    elif choice==2:
        show_task()
    elif choice==3:
        show_by_status()
    elif choice==4:
        complete()
        save_task()
    elif choice==5:
        delete_task()
        save_task()
    elif choice==6:
        rename()
        save_task()
    elif choice==7:
        break