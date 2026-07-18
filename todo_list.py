def print_menu():
    print("\nTodo List Menu:")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Exit")

def get_choice():
    valid_choice = ("1", "2", "3", "4")

    while True:
        choice = input("Enter your choice: ")
        if choice not in valid_choice:
            print("Invalid choice")
        else:
            return choice

def display_tasks(tasks):
    if not tasks:
        print("No tasks in the list.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def add_task(tasks):
    while True:
        task = input("Enter a new task: ").strip()
        if len(task) != 0:
            tasks.append(task)
            break
        else:
            print('Invalid task!')

def remove_task(tasks):
    if not tasks:
        print("No tasks in the list.")
        return

    display_tasks(tasks)

    while True:
        ...

def remove_task(tasks):
    display_tasks(tasks)

    while True:
        try:
            task_number = int(input("Enter the task number: "))
            # if task_number < 1 or task_number > len(tasks):
            if 1 <= task_number <= len(tasks):
                tasks.pop(task_number - 1)
                break
            else:
                raise ValueError
        except ValueError:
            print("Invalid task number.")

def main():
    tasks = []
    while True:
        print_menu()
        choice = get_choice()

        if choice == '1':
            display_tasks(tasks)

        elif choice == '2':
            add_task(tasks)

        elif choice == '3':
            remove_task(tasks)

        else:
            break

        # If choice == '1'
        #   Display tasks
        # Else choice == '2'
        #   Add a task
        #   Ask the user for the task
        #   Add it to a list
        # Else choice == '3'
        #   Remove a task
        #   Loop
        #       Ask the user for the task number
        #       Validate the task number
        #       If invalid, print an error
        #       Else, remove the given task, break
        # Else choice == '4'
        #   Break
        # Else
        #   Print an error

if __name__ == "__main__":
    main()