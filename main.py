import csv


class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority


class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            print("Task deleted successfully.")
        else:
            print("Invalid task number.")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        print("\nTask List:")

        for i, task in enumerate(self.tasks, start=1):
            print(
                f"{i}. {task.name} | "
                f"{task.description} | "
                f"{task.priority}"
            )

    def save_to_csv(self):
        with open(
            "tasks.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(
                ["Name", "Description", "Priority"]
            )

            for task in self.tasks:
                writer.writerow(
                    [
                        task.name,
                        task.description,
                        task.priority
                    ]
                )

        print("Tasks saved successfully.")

    def load_from_csv(self):
        try:
            with open(
                "tasks.csv",
                "r",
                encoding="utf-8"
            ) as file:

                reader = csv.reader(file)

                next(reader)

                for row in reader:
                    task = Task(
                        row[0],
                        row[1],
                        row[2]
                    )

                    self.tasks.append(task)

        except FileNotFoundError:
            pass


todo = ToDoList()

todo.load_from_csv()

while True:

    print("\n===== TO DO LIST =====")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Show Tasks")
    print("4. Save Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Task Name: ")

        description = input("Task Description: ")

        priority = input(
            "Priority (High/Medium/Low): "
        )

        task = Task(
            name,
            description,
            priority
        )

        todo.add_task(task)

    elif choice == "2":

        todo.show_tasks()

        index = int(
            input("Enter task number to delete: ")
        )

        todo.remove_task(index - 1)

    elif choice == "3":

        todo.show_tasks()

    elif choice == "4":

        todo.save_to_csv()

    elif choice == "5":

        todo.save_to_csv()

        print("Exiting program...")

        break

    else:

        print("Invalid option.")