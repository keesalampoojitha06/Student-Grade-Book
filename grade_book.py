
import json

class Student:
    def __init__(self, name):
        self.name = name
        self.marks = {}

    def add_marks(self, course, mark):
        if not 0 <= mark <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.marks[course] = mark

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"


class Course:
    def __init__(self, name):
        self.name = name


def save_students(students):
    data = []
    for student in students:
        data.append({
            "name": student.name,
            "marks": student.marks
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)


def load_students():
    try:
        with open("students.json", "r") as file:
            data = json.load(file)

        students = []
        for item in data:
            student = Student(item["name"])
            student.marks = item["marks"]
            students.append(student)
        return students

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT GRADE BOOK =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Save Data")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Student name: ")
            student = Student(name)

            while True:
                course = input("Course name (or done): ")
                if course.lower() == "done":
                    break

                try:
                    mark = float(input("Enter marks: "))
                    student.add_marks(course, mark)
                except ValueError as error:
                    print("Invalid marks:", error)

            students.append(student)
            save_students(students)
            print("Student added successfully!")

        elif choice == "2":
            for student in students:
                print("\nName:", student.name)
                print("Marks:", student.marks)
                print("Average:", round(student.average(), 2))
                print("Grade:", student.grade())

        elif choice == "3":
            save_students(students)
            print("Data saved!")

        elif choice == "0":
            save_students(students)
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
