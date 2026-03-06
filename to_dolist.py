#to-do list

tasks = []

def show_menu():
    print("\n --- TO-DO list ---")
    print(" 1. Add a task")
    print(" 2. View a task ")
    print(" 3. Mark a task as done")
    print(" 4. Delete a task")
    print(" 5. Exit")

def add_task():
    task = input("Enter task: ")
    tasks.append({"task" : task, "done" : False})  
    print(f"Task '{task}' added! ")

def view_task():
    if not tasks:
        print(" NO tasks yet!")
        return
    print("\nYour tasks: ")
    for index, task in enumerate(tasks, start = 1):
        status = "yes" if task["done"] else "No"
        print(f"{index}. {task['task']} [{status}]")

def mark_done():
    view_task()
    if not tasks:
        return
    try:
        index = int(input("Enter task number to mark done")) - 1
        if 0 <= index <len(tasks):
            tasks[index]["done"] = True 
            print("MARKED AS DONE!")
        else:
            print("Invalid number")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_task()
    if not tasks:
        return
    try:
        index = int(input("Enter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Deleted task: {removed['task']}")
        else:
            print("Invalid number.")
    except ValueError:
        print("Please enter a valid number.")

#heart of program
while True:
    show_menu()
    choice = input("Choose an option between (1-5)")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_task()
    elif choice == '3':
        mark_done()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("Goodbye")
        break
    else:
        print('Invalid choice. Try again.')





