from app.storage import load_tasks, save_tasks
from app.task_manager import add_task, get_tasks, complete_task


def main():
    tasks = load_tasks()

    while True:
        print("\n===== DevTask Manager =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")

            try:
                task = add_task(tasks, title)
                save_tasks(tasks)
                print(f"Task added successfully: {task['title']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            all_tasks = get_tasks(tasks)

            if not all_tasks:
                print("No tasks available.")
            else:
                for task in all_tasks:
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{task['id']}. {task['title']} - {status}")

        elif choice == "3":
            try:
                task_id = int(input("Enter the task ID to complete: "))

                task = complete_task(tasks, task_id)
                save_tasks(tasks)

                print(f"Task completed successfully: {task['title']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            print("Thank you for using DevTask Manager!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()