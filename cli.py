# Simple CLI To-Do List App
# Author: Asma's AI Friend 😊

tasks = []  # empty list for storing tasks

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    print("============================")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        task = input("Enter a new task: ")
        tasks.append(task)
        print(f"✅ Task added: {task}")

    elif choice == '2':
        print("\n📋 Your Tasks:")
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '3':
        if not tasks:
            print("⚠️ No tasks to delete!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            task_no = int(input("Enter task number to delete: "))
            if 0 < task_no <= len(tasks):
                removed = tasks.pop(task_no - 1)
                print(f"🗑️ Task deleted: {removed}")
            else:
                print("Invalid task number!")

    elif choice == '4':
        print("👋 Exiting the app... Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please enter 1–4.")
