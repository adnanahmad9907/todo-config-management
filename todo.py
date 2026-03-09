# todo.py
tasks = []

def add_task(task):
    tasks.append(task)
    print(f'Task "{task}" added.')

def list_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for idx, task in enumerate(tasks, start=1):
            print(f'{idx}. {task}')
def remove_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f'Task "{removed}" removed.')
    else:
        print("Invalid task number.")
if __name__ == "__main__":
    add_task("Finish Assignment")
    add_task("Study Git")
    list_tasks()
    remove_task(0)
    list_tasks()