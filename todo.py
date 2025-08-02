# todo.py

def show_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            if not tasks:
                print("No tasks yet!")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("No tasks file found. Start by adding a task!")

def add_task(task):
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print(f"✅ Task added: {task}")

def delete_task(index):
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
        if index < 1 or index > len(tasks):
            print("⚠️ Invalid task number.")
            return
        removed = tasks.pop(index - 1)
        with open("tasks.txt", "w") as file:
            file.writelines(tasks)
        print(f"🗑️ Task removed: {removed.strip()}")
    except FileNotFoundError:
        print("⚠️ No tasks to delete.")

def main():
    while True:
        print("\n📋 To-Do List:")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Delete task")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            task = input("Enter the task: ")
            add_task(task)
        elif choice == "3":
            try:
                index = int(input("Enter task number to delete: "))
                delete_task(index)
            except ValueError:
                print("⚠️ Please enter a number.")
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
