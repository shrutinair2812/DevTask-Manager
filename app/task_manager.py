def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty.")

    if len(title.strip()) > 100:
        raise ValueError("Task title cannot exceed 100 characters.")


    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    return task


def get_tasks(tasks):
    return [task.copy() for task in tasks]


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise ValueError("Task not found.")