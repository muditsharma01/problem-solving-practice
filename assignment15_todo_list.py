todo = []


def add_task(todo):
    print("Add your task below")
    task = input("Enter your task: ")

    todo.append(task)

    print("Task added successfully!, Here is the task list")
    print(todo)


def mark_task_completed(todo):
    if len(todo) == 0:
        print("No tasks available to complete")
    else:
        print("Your pending tasks:")
        for i in range(len(todo)):
            print(i + 1, ".", todo[i])

        task_number = int(input("Enter the task number you completed: "))

        if task_number >= 1 and task_number <= len(todo):
            completed_task = todo.pop(task_number - 1)
            print("Task completed:", completed_task)
        else:
            print("Invalid task number")


def display_tasks(todo):
    if len(todo) == 0:
        print("No pending tasks")
    else:
        print("Your pending tasks:")
        for i in range(len(todo)):
            print(i+1, ".", todo[i])


while True:
    print("\nChoose which operation you want to perform:")
    print("1. Add new task")
    print("2. Mark task completed and remove")
    print("3. Display tasks")
    print("4. Exit")

    choice = int(input("Enter the choice: "))

    if choice == 1:
        add_task(todo)
    elif choice == 2:
        mark_task_completed(todo)
    elif choice == 3:
        display_tasks(todo)
    elif choice == 4:
        print("Thank you for using the To-Do List")
        break
    else:
        print("Invalid choice")
