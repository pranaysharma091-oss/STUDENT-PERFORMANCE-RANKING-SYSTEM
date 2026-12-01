
students = []

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def add_student():
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll Number Already Exists!")
            return

    name = input("Enter Student Name: ")

    marks = []
    for i in range(5):
        mark = float(input(f"Enter Marks of Subject {i+1}: "))
        if mark < 0 or mark > 100:
            print("Invalid Marks! Enter marks between 0 and 100.")
            return
        marks.append(mark)

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    print("Student Added Successfully!")

def display_students():
    if not students:
        print("No Student Records Found!")
        return

    print("\n----------- STUDENT RECORDS -----------")

    for s in students:
        print("\nRoll Number:", s["roll"])
        print("Name:", s["name"])
        print("Marks:", s["marks"])
        print("Total:", s["total"])
        print("Percentage:", s["percentage"])
        print("Grade:", s["grade"])

def search_student():
    roll = input("Enter Roll Number to Search: ")

    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found!")
            print("Roll Number:", s["roll"])
            print("Name:", s["name"])
            print("Marks:", s["marks"])
            print("Total:", s["total"])
            print("Percentage:", s["percentage"])
            print("Grade:", s["grade"])
            return

    print("Student Not Found!")

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]["total"] < arr[j+1]["total"]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        max_index = i

        for j in range(i+1, n):
            if arr[j]["total"] > arr[max_index]["total"]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1

        while j >= 0 and arr[j]["total"] < key["total"]:
            arr[j+1] = arr[j]
            j -= 1

        arr[j+1] = key

    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr)//2]["total"]

    left = [x for x in arr if x["total"] > pivot]
    middle = [x for x in arr if x["total"] == pivot]
    right = [x for x in arr if x["total"] < pivot]

    return quick_sort(left) + middle + quick_sort(right)

def display_ranking(arr):
    if not arr:
        print("No Student Records Found!")
        return

    print("\n========== STUDENT RANKING ==========")
    print("Rank\tRoll No\tName\t\tTotal\tPercentage\tGrade")

    for i, s in enumerate(arr, 1):
        print(f"{i}\t{s['roll']}\t{s['name']}\t\t{s['total']}\t{s['percentage']:.2f}%\t\t{s['grade']}")

def sort_students():
    if not students:
        print("No Student Records Found!")
        return

    print("\n1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Quick Sort")

    choice = input("Choose Sorting Algorithm: ")

    arr = students.copy()

    if choice == "1":
        arr = bubble_sort(arr)
    elif choice == "2":
        arr = selection_sort(arr)
    elif choice == "3":
        arr = insertion_sort(arr)
    elif choice == "4":
        arr = quick_sort(arr)
    else:
        print("Invalid Choice!")
        return

    display_ranking(arr)

def class_result():
    if not students:
        print("No Student Records Found!")
        return

    total_students = len(students)
    class_average = sum(s["percentage"] for s in students) / total_students
    topper = max(students, key=lambda x: x["total"])
    passed = sum(1 for s in students if s["percentage"] >= 40)

    print("\n========== CLASS RESULT ==========")
    print("Total Students:", total_students)
    print("Class Average:", round(class_average, 2), "%")
    print("Class Topper:", topper["name"])
    print("Topper Percentage:", topper["percentage"], "%")
    print("Passed Students:", passed)
    print("Failed Students:", total_students - passed)

def main():
    while True:
        print("\n====================================")
        print(" STUDENT PERFORMANCE RANKING SYSTEM")
        print("====================================")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Sort Students and Generate Ranking")
        print("5. Class Result")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            sort_students()
        elif choice == "5":
            class_result()
        elif choice == "6":
            print("Thank You for Using Student Performance Ranking System!")
            break
        else:
            print("Invalid Choice! Try Again.")

main()
