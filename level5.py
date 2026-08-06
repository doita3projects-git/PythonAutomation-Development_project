import os
import shutil
import csv
from datetime import datetime

def show_sample_web_data():
    print("\nWeb Page Titles (Sample Data):")
    titles = ["Example Domain", "Sample Heading", "Demo Title"]

    for t in titles:
        print("-", t)

def handle_csv():
    file_name = "students.csv"
    if not os.path.exists(file_name):
        with open(file_name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Marks"])
            writer.writerow(["John", 85])
            writer.writerow(["Alice", 90])

    print("\nCSV Data:")
    with open(file_name, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(" | ".join(row))

def backup_folder():
    source = input("Enter folder path to backup: ").strip()

    if not os.path.exists(source):
        print("Folder not found!")
        return

    backup_dir = "backups"
    os.makedirs(backup_dir, exist_ok=True)

    time_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    destination = os.path.join(backup_dir, f"backup_{time_stamp}")

    try:
        shutil.copytree(source, destination)
        print("Backup created at:", destination)
    except Exception as e:
        print("Error during backup:", e)

def utility_tool():
    while True:
        print("\nMini Utility Tool")
        print("1. Count words in file")
        print("2. Create quick note")
        print("3. Back to main menu")

        choice = input("Choose option: ").strip()
        if choice == "1":
            file_name = input("Enter file name: ").strip()

            if not os.path.exists(file_name):
                print("File not found! Creating sample file...")
                with open(file_name, "w") as f:
                    f.write("This is a sample file for testing")

            with open(file_name, "r") as f:
                text = f.read()
                words = len(text.split())
                print("Total words:", words)
        elif choice == "2":
            note = input("Write your note: ")
            with open("notes.txt", "a") as f:
                f.write(note + "\n")
            print("Note saved!")
        elif choice == "3":
            break

        else:
            print("Invalid option! Try again.")
while True:
    print("\n===== Level 5 Menu (Final Version) =====")
    print("1. Web Scraping (Sample)")
    print("2. Read CSV Data")
    print("3. Backup Folder")
    print("4. Utility Tool")
    print("5. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        show_sample_web_data()

    elif choice == "2":
        handle_csv()

    elif choice == "3":
        backup_folder()

    elif choice == "4":
        utility_tool()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")