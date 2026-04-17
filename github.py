
import json

students = []

# ------------------ LOAD & SAVE ------------------
def load_data():
    global students
    try:
        with open("students.json", "r") as f:
            students = json.load(f)
    except:
        students = []

def save_data():
    with open("students.json", "w") as f:
        json.dump(students, f)

# ------------------ MODULE 1 ------------------
def add_student():
    name = input("Enter name: ").strip().lower()
    sid = input("Enter student ID: ")

    student = {
        "id": sid,
        "name": name,
        "marks": [],
        "attendance": 0
    }

    students.append(student)
    print("Student added!")

def view_students():
    if not students:
        print("No records found")
        return

    print("\n--- STUDENTS ---")
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']}")

def search_student():
    key = input("Enter name to search: ").strip().lower()

    for s in students:
        if s["name"] == key:
            print("Found:", s)
            return

    print("Not found")

def delete_student():
    sid = input("Enter ID to delete: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Deleted successfully")
            return

    print("Student not found")

# ------------------ MODULE 2 ------------------
def add_marks():
    sid = input("Enter student ID: ")

    for s in students:
        if s["id"] == sid:
            m = int(input("Enter marks: "))
            if 0 <= m <= 100:
                s["marks"].append(m)
                print("Marks added")
            else:
                print("Invalid marks")
            return

    print("Student not found")

def attendance():
    sid = input("Enter student ID: ")

    for s in students:
        if s["id"] == sid:
            days = int(input("Total working days: "))
            present = int(input("Days present: "))

            s["attendance"] = (present / days) * 100
            print("Attendance updated")
            return

    print("Student not found")

# ------------------ MODULE 4 ------------------
def analytics():
    if not students:
        print("No data")
        return

    print("\n--- ANALYTICS ---")

    for s in students:
        if s["marks"]:
            avg = sum(s["marks"]) / len(s["marks"])
            print(f"{s['name']} Avg: {avg:.2f}")

            if avg < 40:
                print("⚠ Risk: May Fail")

# ------------------ MENU ------------------
def menu():
    load_data()

    while True:
        print("\n--- SAPAS MENU ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Add Marks")
        print("6. Add Attendance")
        print("7. Analytics")
        print("8. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            add_marks()
        elif choice == "6":
            attendance()
        elif choice == "7":
            analytics()
        elif choice == "8":
            save_data()
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice")

# ------------------ RUN ------------------
menu()