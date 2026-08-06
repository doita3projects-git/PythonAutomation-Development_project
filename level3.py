import os
from datetime import datetime

FILE_NAME = "records.txt"
LOG_FILE = "log.txt"

def log_action(message):
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as log:
        log.write(f"[{time_stamp}] {message}\n")

def load_records():
    records = []

    if not os.path.exists(FILE_NAME):
        return records

    with open(FILE_NAME, "r") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 2:
                name, age = parts
                records.append({"name": name, "age": age})

    return records

def save_records(records):
    with open(FILE_NAME, "w") as file:
        for rec in records:
            file.write(f"{rec['name']},{rec['age']}\n")

    print("Records saved successfully!")
    log_action("Records saved")

def add_record(records):
    name = input("Enter name: ").strip()
    age = input("Enter age: ").strip()

    for rec in records:
        if rec["name"] == name and rec["age"] == age:
            print("Record already exists!")
            return

    records.append({"name": name, "age": age})
    print("Record added successfully!")
    log_action(f"Added record: {name}, {age}")

def view_records(records):
    if not records:
        print("No records available.")
        return

    print("\nCurrent Records:")
    for i, rec in enumerate(records, start=1):
        print(f"{i}. Name: {rec['name']}, Age: {rec['age']}")

def read_file():
    if not os.path.exists(FILE_NAME):
        print("File not found.")
        return

    print("\nFile Content:")
    with open(FILE_NAME, "r") as file:
        for line in file:
            print(line.strip())

records = load_records()
print("Records loaded successfully!")

while True:
    print("\n===== Record Management System =====")
    print("1. Add Record")
    print("2. View Records")
    print("3. Save Records")
    print("4. Reload Records from File")
    print("5. Read File Content")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_record(records)

    elif choice == "2":
        view_records(records)

    elif choice == "3":
        save_records(records)

    elif choice == "4":
        records = load_records()
        print("Records reloaded from file.")

    elif choice == "5":
        read_file()

    elif choice == "6":
        print("Exiting program...")
        log_action("Program exited")
        break

    else:
        print("Invalid choice! Please try again.")