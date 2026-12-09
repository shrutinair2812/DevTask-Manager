def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty.")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    return task


def get_tasks(tasks):
    return tasks


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] != task_id:
            task["completed"] = True #intentional bug
            return task

    raise ValueError("Task not found.")