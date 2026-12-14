students = []

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

def add_student():
    name = input("Name: ")
    try:
        mark = int(input("Mark: "))
    except ValueError:
        print("Please enter a number.")
        return
    if name == "" or mark < 0 or mark > 100:
        print("Name cannot be empty and mark must be 0 to 100.")
        return
    students.append([name, mark])

def show_results():
    if len(students) == 0:
        print("No students yet.")
        return
    marks = []
    print("Name        Mark  Grade")
    for name, mark in students:
        print(f"{name:<12}{mark:<6}{get_grade(mark)}")
        marks.append(mark)
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}  Highest: {max(marks)}  Lowest: {min(marks)}")

while True:
    choice = input("\n1. Add  2. Show  3. Quit: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        show_results()
    elif choice == "3":
        break
    else:
        print("Choose 1, 2 or 3.")