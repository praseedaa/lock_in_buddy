a=int(input())
tasks=[]
def display_tasks():
    print("""
    1. Add Task
    2. View Task
    3. Delete Task
    4. Mark Task as Completed
    5. Exit""")
    print("Enter your choice: ")
def add_task():
    task=input("enter the task!")
    tasks.append({"Task":task,"Done":"False"})
    print(f"task '{task}' added!")
def view_task():
    if not tasks:
        print("no tasks available!")
    else:
        for i,j in enumerate(tasks):
            print(f"{i+1}. {j['Task']} - {'Completed' if j['Done']=='True' else 'Not Completed'}")
def mark_done():
    view_task()
    if not tasks:
        return 
    try:
        task_num=int(input("Enter the task number to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num-1]["Done"]="True"
            print(f"Task '{tasks[task_num-1]['Task']}' marked as completed!")
        else:
            print("Invalid task number!") 
    except ValueError:
        print("Please enter a valid task number!")
def delete_task():
    view_task()
    if not tasks:
        return
    try:
        task_num=int(input("Enter the task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed_task=tasks.pop(task_num-1)
            print(f"Task '{removed_task['Task']}' deleted!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid task number!")
while True:
    display_tasks()
    choice=input("choose!")
    try:
        if choice=="1":
            add_task()
        elif choice=="2":
            view_task()
        elif choice=="3":
            mark_done()
        elif choice=="4":
            delete_task()
        elif choice=="5":
            print("bye!")
            break
    except ValueError:
        print("please enter a valid choice!")