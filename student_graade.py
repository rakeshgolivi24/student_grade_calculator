# import sqlite3

# conn = sqlite3.connect('student_grades.db')
# cursor = conn.cursor()


# subjects = ["python", "Mathematics", "English", "physics","Data Analysis"]


# class Student:
#     def __init__(self, roll_no, name, age, class_name, marks):
#         self.roll_no = roll_no
#         self.name = name
#         self.age = age
#         self.class_name = class_name
#         self.marks = marks

# def sub_marks():
#     a = []
#     print("Enter marks for the following subjects:")
#     for i in subjects:
#         a.append(int(input(f"Enter marks for {i}: ")))
#     return a

# def add_student():
#     roll_no = int(input("Enter roll number: "))
#     name = input("Enter Name: ")
    

#     cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll_no,))
#     existing_student = cursor.fetchone()
#     if existing_student:
#         print("The student already existed!")
#     else:
#         age = int(input("Enter Age: "))
#         class_name = input("Enter Class: ")
#         s = sub_marks()
#         cursor.execute("INSERT INTO students (roll_no, name, age, class_name) VALUES (?, ?, ?, ?)", (roll_no, name, age, class_name,))
#         cursor.execute("INSERT INTO marks (roll_no, python, Mathematics, English, physics, Data_Analysis) VALUES (?, ?, ?, ?, ?, ?)", (roll_no, s[0], s[1], s[2], s[3], s[4]))
#         conn.commit()

# def display_student():
#     roll_no = int(input("Enter roll number: "))
#     cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll_no,))
#     student = cursor.fetchone()
#     if student:
#         print(f"Roll Number: {roll_no}")
#         print(f"Name: {student[1]}")
#         print(f"Age: {student[2]}")
#         print(f"Class: {student[3]}")
#         print(f"Marks:")
#         cursor.execute("SELECT * FROM marks WHERE roll_no=?", (roll_no,))
#         marks = cursor.fetchone()
#         if marks:
#             for i, mark in zip(subjects, marks[1:]):
#                 print(f"{i}: {mark}")
#     else:
#         print("Student not found.")

# def display_all_students():
#     cursor.execute("SELECT * FROM students")
#     students = cursor.fetchall()
#     if not students:
#         print("No students found.")
#     else:
#         for student in students:
#             print(f"Roll Number: {student[0]}")
#             print(f"Name: {student[1]}")
#             print(f"Age: {student[2]}")
#             print(f"Class: {student[3]}")
#             print(f"Marks:")
#             cursor.execute("SELECT * FROM marks WHERE roll_no=?", (student[0],))
#             marks = cursor.fetchone()
#             if marks:
#                 for i, mark in zip(subjects, marks[1:]):
#                     print(f"{i}: {mark}")
#             print("--------------------")

# def class_performance_analysis():
#     cursor.execute("SELECT * FROM students")
#     students = cursor.fetchall()
#     if not students:
#         print("No students found.")
#         return

#     total_marks = [0] * len(subjects)
#     for student in students:
#         cursor.execute("SELECT * FROM marks WHERE roll_no=?", (student[0],))
#         marks = cursor.fetchone()
#         if marks:
#             for i, mark in enumerate(marks[1:]):
#                 total_marks[i] += mark

#     print("Class Performance Analysis:")
#     for i, subject in enumerate(subjects):
#         average = total_marks[i] / len(students)
#         print(f"Average marks in {subject}: {average:.2f}")

# def student_performance():
#     roll_no = int(input("Enter roll number: "))
#     cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll_no,))
#     student = cursor.fetchone()
#     if student:
#         cursor.execute("SELECT * FROM marks WHERE roll_no=?", (roll_no,))
#         marks = cursor.fetchone()
#         if marks:
#             total_marks = sum(marks[1:])
#             average_marks = total_marks / len(subjects)
#             print(f"Total Marks: {total_marks}")
#             print(f"Average Marks: {average_marks:.2f}")
#     else:
#         print("Student not found.")


# def delete_student():
#     roll_no = int(input("Enter roll number to delete: "))
#     cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll_no,))
#     student = cursor.fetchone()
#     if student:
#         cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
#         cursor.execute("DELETE FROM marks WHERE roll_no=?", (roll_no,))
#         print(f"Student with roll number {roll_no} has been deleted.")
#     else:
#         print("Student not found.")

# def find_class_topper():
#     cursor.execute("SELECT * FROM students")
#     students = cursor.fetchall()
#     if not students:
#         print("No students found.")
#         return

#     topper_roll_no = None
#     topper_total_marks = -1

#     for student in students:
#         roll_no = student[0]
#         cursor.execute("SELECT * FROM marks WHERE roll_no=?", (roll_no,))
#         marks = cursor.fetchone()
#         if marks:
#             total_marks = sum(marks[1:])
#         if total_marks > topper_total_marks:
#             topper_total_marks = total_marks
#             topper_roll_no = roll_no

#     if topper_roll_no is not None:
#         topper_student = students[topper_roll_no]
#         print(f"Class Topper: {topper_student[1]} (Roll Number: {topper_roll_no}) with Total Marks: {topper_total_marks}")
#     else:
#         print("No students found.")
# def main():
#     a = 0
#     while a != 8:
#         print("========================================")
#         print("STUDENT GRADE CALCULATOR")
#         print("========================================")
#         print("1. Add Student")
#         print("2. Display Student Result")
#         print("3. Display All Students")
#         print("4. Class Performance Analysis")
#         print("5. Find Class Topper")
#         print("6. Delete Student")
#         print("7. Student Performance")
#         print("8. Exit")
#         print("========================================")
#         a = int(input("Enter your choice: "))
#         if a == 1:
#             add_student()
#         elif a == 2:
#             display_student()
#         elif a == 3:
#             display_all_students()
#         elif a == 4:
#             class_performance_analysis()
#         elif a == 5:
#             find_class_topper()
#         elif a == 6:
#             delete_student()
#         elif a == 7:
#             student_performance()
#         else:
#             print("Invalid choice. Please try again.")

# main()






import sqlite3


class Student:

    # Class attributes
    subjects = [
        "Python",
        "Mathematics",
        "English",
        "Physics",
        "Data Analysis"
    ]

    conn = sqlite3.connect("student_grades.db")
    cursor = conn.cursor()

    # Constructor
    def __init__(self, roll_no, name, age, class_name, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.class_name = class_name
        self.marks = marks

    # Create database tables
    @classmethod
    def create_tables(cls):

        cls.cursor.execute("PRAGMA foreign_keys = ON")

        cls.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                class_name TEXT NOT NULL
            )
        """)

        cls.cursor.execute("""
            CREATE TABLE IF NOT EXISTS marks (
                roll_no INTEGER PRIMARY KEY,
                python INTEGER NOT NULL,
                Mathematics INTEGER NOT NULL,
                English INTEGER NOT NULL,
                physics INTEGER NOT NULL,
                Data_Analysis INTEGER NOT NULL,
                FOREIGN KEY (roll_no)
                    REFERENCES students(roll_no)
                    ON DELETE CASCADE
            )
        """)

        cls.conn.commit()

    # Accept valid subject marks
    @classmethod
    def sub_marks(cls):

        marks = []

        print("\nEnter marks for the following subjects:")

        for subject in cls.subjects:

            while True:

                mark = int(input(f"Enter marks for {subject}: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                print("Marks must be between 0 and 100!")

        return marks

    # Search student and return a Student object
    @classmethod
    def search_student(cls, roll_no):

        cls.cursor.execute("""
            SELECT students.roll_no,
                   students.name,
                   students.age,
                   students.class_name,
                   marks.python,
                   marks.Mathematics,
                   marks.English,
                   marks.physics,
                   marks.Data_Analysis
            FROM students
            INNER JOIN marks
            ON students.roll_no = marks.roll_no
            WHERE students.roll_no = ?
        """, (roll_no,))

        record = cls.cursor.fetchone()

        if record:
            return cls(
                record[0],
                record[1],
                record[2],
                record[3],
                list(record[4:])
            )

        return None

    # Add student
    @classmethod
    def add_student(cls):

        roll_no = int(input("Enter roll number: "))

        cls.cursor.execute(
            "SELECT roll_no FROM students WHERE roll_no = ?",
            (roll_no,)
        )

        if cls.cursor.fetchone():
            print("Student already exists!")
            return

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        class_name = input("Enter class: ")
        marks = cls.sub_marks()

        # Create Student object
        student = cls(roll_no, name, age, class_name, marks)

        with cls.conn:

            cls.cursor.execute("""
                INSERT INTO students
                (roll_no, name, age, class_name)
                VALUES (?, ?, ?, ?)
            """, (
                student.roll_no,
                student.name,
                student.age,
                student.class_name
            ))

            cls.cursor.execute("""
                INSERT INTO marks
                (roll_no, python, Mathematics, English,
                 physics, Data_Analysis)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (student.roll_no, *student.marks))

        print("Student added successfully!")

    # Display individual student details
    def display(self):

        print("\n------------------------------")
        print(f"Roll Number : {self.roll_no}")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Class       : {self.class_name}")

        print("\nSubject Marks:")

        for subject, mark in zip(self.subjects, self.marks):
            print(f"{subject}: {mark}")

        print(f"\nTotal Marks   : {self.total_marks()}")
        print(f"Average Marks : {self.average_marks():.2f}")
        print("------------------------------")

    # Display student result
    @classmethod
    def display_student(cls):

        roll_no = int(input("Enter roll number: "))

        student = cls.search_student(roll_no)

        if student:
            student.display()
        else:
            print("Student not found!")

    # Retrieve all students as objects
    @classmethod
    def get_all_students(cls):

        cls.cursor.execute("""
            SELECT students.roll_no,
                   students.name,
                   students.age,
                   students.class_name,
                   marks.python,
                   marks.Mathematics,
                   marks.English,
                   marks.physics,
                   marks.Data_Analysis
            FROM students
            INNER JOIN marks
            ON students.roll_no = marks.roll_no
            ORDER BY students.roll_no
        """)

        records = cls.cursor.fetchall()

        students_list = []

        for record in records:

            student = cls(
                record[0],
                record[1],
                record[2],
                record[3],
                list(record[4:])
            )

            students_list.append(student)

        return students_list

    # Display all students
    @classmethod
    def display_all_students(cls):

        students = cls.get_all_students()

        if not students:
            print("No students found!")
            return

        for student in students:
            student.display()

    # Calculate total marks
    def total_marks(self):

        return sum(self.marks)

    # Calculate average marks
    def average_marks(self):

        return self.total_marks() / len(self.subjects)

    # Calculate grade
    def calculate_grade(self):

        average = self.average_marks()

        if average >= 90:
            return "A+"

        elif average >= 80:
            return "A"

        elif average >= 70:
            return "B"

        elif average >= 60:
            return "C"

        elif average >= 50:
            return "D"

        else:
            return "F"

    # Individual student performance
    @classmethod
    def student_performance(cls):

        roll_no = int(input("Enter roll number: "))

        student = cls.search_student(roll_no)

        if student:

            print("\n===== STUDENT PERFORMANCE =====")
            print(f"Name          : {student.name}")
            print(f"Roll Number   : {student.roll_no}")
            print(f"Total Marks   : {student.total_marks()}")
            print(f"Average Marks : {student.average_marks():.2f}")
            print(f"Grade         : {student.calculate_grade()}")

        else:
            print("Student not found!")

    # Class performance analysis
    @classmethod
    def class_performance_analysis(cls):

        class_name = input("Enter class name: ")

        students = [
            student for student in cls.get_all_students()
            if student.class_name.lower() == class_name.lower()
        ]

        if not students:
            print("No students found in this class!")
            return

        total_marks = [0] * len(cls.subjects)

        for student in students:

            for i, mark in enumerate(student.marks):
                total_marks[i] += mark

        print("\n===== CLASS PERFORMANCE ANALYSIS =====")
        print(f"Class: {class_name}")
        print(f"Total Students: {len(students)}")

        for i, subject in enumerate(cls.subjects):

            average = total_marks[i] / len(students)

            print(f"Average marks in {subject}: {average:.2f}")

    # Find class topper
    @classmethod
    def find_class_topper(cls):

        class_name = input("Enter class name: ")

        students = [
            student for student in cls.get_all_students()
            if student.class_name.lower() == class_name.lower()
        ]

        if not students:
            print("No students found in this class!")
            return

        topper = students[0]

        for student in students:

            if student.total_marks() > topper.total_marks():
                topper = student

        print("\n===== CLASS TOPPER =====")
        print(f"Name        : {topper.name}")
        print(f"Roll Number : {topper.roll_no}")
        print(f"Total Marks : {topper.total_marks()}")
        print(f"Average     : {topper.average_marks():.2f}")
        print(f"Grade       : {topper.calculate_grade()}")

    # Delete student
    @classmethod
    def delete_student(cls):

        roll_no = int(input("Enter roll number to delete: "))

        cls.cursor.execute(
            "SELECT roll_no FROM students WHERE roll_no = ?",
            (roll_no,)
        )

        if not cls.cursor.fetchone():
            print("Student not found!")
            return

        with cls.conn:

            cls.cursor.execute(
                "DELETE FROM marks WHERE roll_no = ?",
                (roll_no,)
            )

            cls.cursor.execute(
                "DELETE FROM students WHERE roll_no = ?",
                (roll_no,)
            )

        print("Student deleted successfully!")

    # Update student
    @classmethod
    def update_student(cls):

        roll_no = int(input("Enter roll number to update: "))

        student = cls.search_student(roll_no)

        if not student:
            print("Student not found!")
            return

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        class_name = input("Enter new class: ")
        marks = cls.sub_marks()

        with cls.conn:

            cls.cursor.execute("""
                UPDATE students
                SET name = ?, age = ?, class_name = ?
                WHERE roll_no = ?
            """, (name, age, class_name, roll_no))

            cls.cursor.execute("""
                UPDATE marks
                SET python = ?,
                    Mathematics = ?,
                    English = ?,
                    physics = ?,
                    Data_Analysis = ?
                WHERE roll_no = ?
            """, (*marks, roll_no))

        print("Student updated successfully!")

    # Close database connection
    @classmethod
    def close_connection(cls):

        cls.conn.close()


# Main Program
def main():

    Student.create_tables()

    try:

        while True:

            print("\n========================================")
            print("     STUDENT GRADE MANAGEMENT SYSTEM")
            print("========================================")
            print("1. Add Student")
            print("2. Display Student Result")
            print("3. Display All Students")
            print("4. Class Performance Analysis")
            print("5. Find Class Topper")
            print("6. Delete Student")
            print("7. Student Performance")
            print("8. Update Student")
            print("9. Exit")
            print("========================================")

            try:

                choice = int(input("Enter your choice: "))

                if choice == 1:
                    Student.add_student()

                elif choice == 2:
                    Student.display_student()

                elif choice == 3:
                    Student.display_all_students()

                elif choice == 4:
                    Student.class_performance_analysis()

                elif choice == 5:
                    Student.find_class_topper()

                elif choice == 6:
                    Student.delete_student()

                elif choice == 7:
                    Student.student_performance()

                elif choice == 8:
                    Student.update_student()

                elif choice == 9:
                    print("Thank you! Exiting program...")
                    break

                else:
                    print("Invalid choice! Try again.")

            except ValueError:
                print("Invalid input! Please enter a valid number.")

            except sqlite3.Error as error:
                print("Database error:", error)

    finally:

        Student.close_connection()


if __name__ == "__main__":
    main()