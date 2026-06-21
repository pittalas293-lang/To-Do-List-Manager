tasks = []


def add_task():
    title = input("Enter Task: ")

    task = {
        "title": title,
        "status": "Pending"
    }

    tasks.append(task)

    print("Task Added Successfully")


def view_tasks():

    if len(tasks) == 0:
        print("No Tasks Available")
        return

    print("\n----- TASKS -----")

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['title']} - {task['status']}")


def update_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):

        new_title = input("Enter New Task: ")

        tasks[num - 1]["title"] = new_title

        print("Task Updated Successfully")

    else:
        print("Invalid Task Number")


def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):

        removed = tasks.pop(num - 1)

        print(f"{removed['title']} Deleted")

    else:
        print("Invalid Task Number")


def complete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = int(input("Enter Task Number: "))

    if 1 <= num <= len(tasks):

        tasks[num - 1]["status"] = "Completed"

        print("Task Marked Completed")

    else:
        print("Invalid Task Number")


def save_tasks():

    file = open("tasks.txt", "w")

    for task in tasks:

        line = task["title"] + "," + task["status"] + "\n"

        file.write(line)

    file.close()

    print("Tasks Saved Successfully")


def load_tasks():

    try:

        file = open("tasks.txt", "r")

        tasks.clear()

        for line in file:

            title, status = line.strip().split(",")

            task = {
                "title": title,
                "status": status
            }

            tasks.append(task)

        file.close()

    except FileNotFoundError:
        pass


def task_count():

    print(f"Total Tasks: {len(tasks)}")


load_tasks()

while True:

    print("\n===== TO DO LIST MANAGER =====")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Save Tasks")
    print("7. Total Tasks")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        complete_task()

    elif choice == "6":
        save_tasks()

    elif choice == "7":
        task_count()

    elif choice == "8":

        save_tasks()

        print("Thank You")

        break

    else:
        print("Invalid Choice")