from datetime import datetime
from storage import load_tasks, save_tasks

tasks = load_tasks()

def add_task():
    title = input("Enter task title: ").strip()
    priority = input("Priority (Low/Medium/High): ").strip()
    due_date = input("Due date (YYYY-MM-DD): ").strip()

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- TASK LIST ---")
    for task in tasks:
        print(
            f"[{task['id']}] "
            f"{task['title']} | "
            f"{task['priority']} | "
            f"{task['status']} | "
            f"Due: {task['due_date']}"
        )

def mark_task_completed():
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        task_id = int(input("Enter task ID to mark as completed: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Completed":
                print("Task is already completed.")
            else:
                task["status"] = "Completed"
                save_tasks(tasks)
                print("Task marked as completed successfully!")
            return

    print("Task ID not found.")

def delete_task():
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task ID not found.")
