import os
import shutil

TASK_FILE = "tasks.txt"
DATA_FILE = "numbers.txt"

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Folder not found! Please check the path.")
        return

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            if "." in file:
                ext = file.split(".")[-1]
            else:
                ext = "others"

            new_folder = os.path.join(folder_path, ext.upper() + "_files")
            os.makedirs(new_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(new_folder, file))

    print("Files organized successfully!")

def generate_report():
    students = [
        {"name": "John", "marks": 85},
        {"name": "Alice", "marks": 92},
        {"name": "Bob", "marks": 74}
    ]

    print("\nStudent Report:")
    for s in students:
        grade = "A" if s["marks"] >= 90 else "B" if s["marks"] >= 75 else "C"
        print(f"{s['name']} - Marks: {s['marks']} - Grade: {grade}")

def add_task():
    task = input("Enter task: ")
    with open(TASK_FILE, "a") as f:
        f.write(task + "\n")
    print("Task saved successfully!")


def view_tasks():
    if not os.path.exists(TASK_FILE):
        open(TASK_FILE, "w").close()  # create empty file

    print("\nYour Tasks:")
    with open(TASK_FILE, "r") as f:
        tasks = f.readlines()

        if not tasks:
            print("No tasks yet.")
        else:
            for i, line in enumerate(tasks, start=1):
                print(f"{i}. {line.strip()}")

def analyze_numbers():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            f.write("10\n20\n30\n40\n")
        print("Data file created with default values.")

    with open(DATA_FILE, "r") as f:
        numbers = []

        for line in f:
            line = line.strip()
            if line.isdigit():
                numbers.append(int(line))

    if numbers:
        total = sum(numbers)
        avg = total / len(numbers)
        maximum = max(numbers)

        print("\nData Analysis:")
        print("Total:", total)
        print("Average:", avg)
        print("Maximum:", maximum)
    else:
        print("No valid numbers found in file.")

while True:
    print("\n===== Automation Menu (Error-Proof) =====")
    print("1. Organize Files")
    print("2. Generate Student Report")
    print("3. Add Task")
    print("4. View Tasks")
    print("5. Analyze Numbers")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        path = input("Enter folder path: ")
        organize_files(path)

    elif choice == "2":
        generate_report()

    elif choice == "3":
        add_task()

    elif choice == "4":
        view_tasks()

    elif choice == "5":
        analyze_numbers()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")