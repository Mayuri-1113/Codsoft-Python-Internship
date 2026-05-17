tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks available.\n")
    else:
        print("\n===== YOUR TASKS =====")
        for i, task in enumerate(tasks, start=1):
            status = "✔ Completed" if task["done"] else "✘ Pending"
            print(f"{i}. {task['title']} - {status}")
        print()

while True:
    print("====== TO-DO LIST APP ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter task: ")
        tasks.append({"title": title, "done": False})
        print("✅ Task Added Successfully!\n")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        try:
            task_num = int(input("Enter task number to complete: "))
            tasks[task_num - 1]["done"] = True
            print("✅ Task Completed!\n")
        except:
            print("❌ Invalid Task Number!\n")

    elif choice == "4":
        show_tasks()
        try:
            task_num = int(input("Enter task number to delete: "))
            tasks.pop(task_num - 1)
            print("🗑 Task Deleted!\n")
        except:
            print("❌ Invalid Task Number!\n")

    elif choice == "5":
        print("👋 Exiting App...")
        break

    else:
        print("❌ Invalid Choice!\n") 
