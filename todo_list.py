import json
import os

TASKS_FILE = "todo_list.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    description = input("Enter task description: ").strip()
    if description:
        tasks.append({"description": description, "completed": False})
        print("✅ Task added!")
    else:
        print("⚠️ Task description cannot be empty.")

def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks found.")
        return
    print("\n📝 To-Do List:")
    for idx, task in enumerate(tasks, start=1):
        status = "✅" if task["completed"] else "❌"
        print(f"{idx}. [{status}] {task['description']}")
    print()

def mark_complete(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to mark as complete: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            print("✅ Task marked as completed!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            deleted = tasks.pop(index)
            print(f"🗑️ Task '{deleted['description']}' deleted.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def update_task(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to update: ")) - 1
        if 0 <= index < len(tasks):
            new_desc = input("Enter new description: ").strip()
            if new_desc:
                tasks[index]["description"] = new_desc
                print("✏️ Task updated.")
            else:
                print("⚠️ Description cannot be empty.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def main():
    tasks = load_tasks()
    
    while True:
        print("\n==== TO-DO LIST MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Completed")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Save & Exit")
        
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_complete(tasks)
        elif choice == '4':
            update_task(tasks)
        elif choice == '5':
            delete_task(tasks)
        elif choice == '6':
            save_tasks(tasks)
            print("💾 Tasks saved. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select from 1 to 6.")

if __name__ == "__main__":
    main()
