import json
import os
import argparse
from tabulate import tabulate

FILE_NAME = "tasks.json"





# Load tasks from file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# CREATE DYNAMIC ID 
def create_id(tasks):
    if not tasks:
        return 1

    return max((task["id"] for task in tasks), default=0) + 1


# Add a new task
def add_task(tasks, title):
    new_id = create_id(tasks)
    tasks.append({ "id":new_id,"title": title, "status": 'to do'})
    save_tasks(tasks)
    print(f"Task added: {title}")
    #display the list in table 
    list_tasks(tasks)

# update task
def update_task(tasks, task_id, title=None, status=None):
    for task in tasks:
        if task["id"] == task_id:

            if title:
                task["title"] = title

            if status:
                if status not in ["todo","in progress", "done"]:
                    print("Invalid status. Use 'todo' , 'in progress' or 'done' ")
                    return
                task["status"] = status



            save_tasks(tasks)
            print("Task updated successfully!")
            list_tasks(tasks, task_id)   
            return

    print("Task not found.")

# delete task
def delete_task(tasks, task_id):

    #how many task exist before deletion
    original_len = len(tasks)

    #creating a new list, but the original list outside the function is NOT updated
    tasks[:] = [task for task in tasks if task["id"] != task_id]

    if len(tasks) == original_len:
        print("Task not found.")
    else:
        save_tasks(tasks)
        print("Task deleted!")


# Display all tasks
def list_tasks(tasks, id=None):
     
    if id is not None:
        tasks = [task for task in tasks if task["id"] == id]

    #display the list in table 
    table = []
    for task in tasks:
        table.append([
            task["id"],
            task["title"],
            task["status"],
           
        ])

    print(tabulate(table, tablefmt="grid", headers=["Id", "Description", "Status"],) or "Nothing to display")

# Mark task as status
def complete_task(tasks, index, title):
    try:
      
        tasks[index]["title"] = title
        save_tasks(tasks)
        print("Task marked as status!")
    except IndexError:
        print("Invalid task number.")

# Main CLI loop
def main():
    tasks = load_tasks()
    
    parser = argparse.ArgumentParser(description="To-Do CLI App")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")

    # list
    subparsers.add_parser("list")

    # update
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("id", type=int)
    update_parser.add_argument("--title", type=str)
    update_parser.add_argument("--status", type=str)

      # delete
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)


    args = parser.parse_args()

    if args.command == "add":
            title = input("Enter task: ")
            add_task(tasks, title)

    elif args.command == "list":
            list_tasks(tasks)

    elif args.command == "update":
       update_task(tasks, args.id, args.title, args.status)
    
    elif args.command == "delete":
       delete_task(tasks, args.id)
       


            


if __name__ == "__main__":
    main()





