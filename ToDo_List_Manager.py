import json

tasks=[]

def load():
    global tasks
    try:
        with open("tasks.json", "r") as f:
            task = json.load(f)
    except:
        tasks=[]

def save():
    with open("task.json","w") as f:
        json.dump(tasks,f)

def add_tasks():
    id=tasks[-1]["id"] + 1 if tasks else 1
    t=input("Enter Task: ")
    tasks.append({"id": id,"task": t, "done": False})
    save()
    print("Added")

def view_tasks():
    task=load()
    for t in tasks:
        status="Done" if t["done"] else "Pending"
        print(id, t["task"], "-", status)

def complete_tasks():
    id=int(input("Task id: "))
    tasks[id]["done"]=True
    save()

def delete_tasks():
    id=int(input("Task id: "))
    tasks.pop(id)
    save()

def exit():
    while True:
        break

load()


print("\n 1. Add Task \n 2. View Taks \n 3. Complete Task \n 4. Delete Task \n 5. Exit")
choice=input("Enter your choice: ")

if choice=="1":
    add_tasks()
elif choice=="2":
    view_tasks()
elif choice=="3":
    complete_tasks()
elif choice=="4":
    delete_tasks()
elif choice=="5":
    exit()
else:
    print("None")