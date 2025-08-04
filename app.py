import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import uuid
import datetime
from ai_classifier import classify_task
from calendar_sync import add_event_to_google_calendar

TASKS_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task_ui():
    title = simpledialog.askstring("Task Title", "Enter task title:")
    description = simpledialog.askstring("Task Description", "Enter task description:")
    due_date = simpledialog.askstring("Due Date", "Enter due date (YYYY-MM-DD):")

    if not (title and description and due_date):
        messagebox.showerror("Error", "All fields are required.")
        return

    priority = classify_task(description)
    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "created_at": datetime.datetime.now().isoformat(),
        "status": "pending"
    }

    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    add_event_to_google_calendar(task)
    messagebox.showinfo("Task Added", f"Task added with priority: {priority}")

def list_tasks_ui():
    tasks = load_tasks()
    task_text = ""
    for t in tasks:
        task_text += f"\n📝 {t['title']} ({t['status']})\n{t['description']}\nDue: {t['due_date']} | Priority: {t['priority']}\nID: {t['id']}\n"

    if not task_text:
        task_text = "No tasks found."
    messagebox.showinfo("All Tasks", task_text)

def delete_task_ui():
    task_id = simpledialog.askstring("Delete Task", "Enter task ID to delete:")
    tasks = load_tasks()
    updated_tasks = [t for t in tasks if t['id'] != task_id]
    if len(updated_tasks) != len(tasks):
        save_tasks(updated_tasks)
        messagebox.showinfo("Deleted", "Task deleted successfully.")
    else:
        messagebox.showerror("Not Found", "Task ID not found.")

def recommend_task_ui():
    tasks = load_tasks()
    pending = [t for t in tasks if t['status'] == 'pending']
    if not pending:
        messagebox.showinfo("Done!", "No pending tasks left.")
        return

    sorted_tasks = sorted(pending, key=lambda x: ["Do First", "Schedule", "Delegate", "Eliminate"].index(x['priority']))
    top = sorted_tasks[0]
    msg = f"🔔 Next Task: {top['title']}\n\n{top['description']}\nDue: {top['due_date']} | Priority: {top['priority']}\nID: {top['id']}"
    messagebox.showinfo("Next Recommended Task", msg)

# GUI Setup
root = tk.Tk()
root.title("🧠 AI Task Manager")
root.geometry("400x400")

tk.Button(root, text="➕ Add Task", width=30, command=add_task_ui).pack(pady=10)
tk.Button(root, text="📋 List Tasks", width=30, command=list_tasks_ui).pack(pady=10)
tk.Button(root, text="🗑️ Delete Task", width=30, command=delete_task_ui).pack(pady=10)
tk.Button(root, text="🔔 Recommend Next Task", width=30, command=recommend_task_ui).pack(pady=10)
tk.Button(root, text="🚪 Exit", width=30, command=root.destroy).pack(pady=10)

root.mainloop()
