tasks = []
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass
# Add a new task
def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    with open("tasks.txt", "w") as file:
        for t in tasks:
            file.write(t + "\n")
    print("Task added successfully!")
# View all tasks
def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)
# Remove a task
def remove_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        number = int(input("Enter task number to remove: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)

            with open("tasks.txt", "w") as file:
                for t in tasks:
                    file.write(t + "\n")
            print(removed, "removed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
load_tasks()
while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Thank you for using To-Do List!")
        break
    else:
        print("Invalid choice. Please try again.")
