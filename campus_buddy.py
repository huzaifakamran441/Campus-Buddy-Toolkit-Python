tudent_name = ""
student_id = ""
timetable = []
assignments = []
exam_schedule = []
attendance_records = []
expenses = []
campus_events = []
study_blocks = []
grades = []


def get_text(prompt, default=""):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        elif default != "":
            return default
        else:
            print("Please enter something.")


def get_number(prompt, minimum=0, maximum=None):
    while True:
        value = input(prompt)
        try:
            number = int(value)
            if number < minimum:
                print("Number is too small.")
            elif maximum is not None and number > maximum:
                print("Number is too large.")
            else:
                return number
        except ValueError:
            print("Please enter a whole number.")


def get_float(prompt, minimum=0.0):
    while True:
        value = input(prompt)
        try:
            number = float(value)
            if number < minimum:
                print("Number is too small.")
            else:
                return number
        except ValueError:
            print("Please enter a valid number.")


def get_choice(prompt, choices):
    while True:
        choice = input(prompt).strip()
        if choice in choices:
            return choice
        else:
            print("Invalid choice. Try again.")


def setup_profile():
    global student_name, student_id
    print("\n--- Student Profile Setup ---")
    student_name = get_text("Enter student name: ").title()
    student_id = get_text("Enter registration number: ").upper()
    print("Profile updated successfully.")
    print("Name:", student_name)
    print("Registration No.:", student_id)


def manage_timetable():
    while True:
        print("\n--- Timetable Manager ---")
        print("1. Add class")
        print("2. View timetable")
        print("3. Remove class")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            day = get_text("Day: ").title()
            subject = get_text("Subject name: ").title()
            start_time = get_text("Start time: ")
            end_time = get_text("End time: ")
            room = get_text("Room / venue: ", "Not specified")
            timetable.append([day, subject, start_time, end_time, room])
            print("Class added.")

        elif choice == "2":
            if len(timetable) == 0:
                print("No classes have been added.")
            else:
                number = 1
                for item in timetable:
                    print(number, item[0], item[1], item[2], "to", item[3], item[4])
                    number = number + 1

        elif choice == "3":
            if len(timetable) == 0:
                print("No classes have been added.")
            else:
                number = 1
                for item in timetable:
                    print(number, item[0], item[1], item[2], "to", item[3], item[4])
                    number = number + 1
                number = get_number("Enter class number to remove: ", 1, len(timetable))
                removed = timetable.pop(number - 1)
                print("Removed:", removed[1])
        else:
            break


def view_assignments(show_all=True):
    print("\n--- Assignment List ---")
    if len(assignments) == 0:
        print("No assignments have been added.")
        return

    count = 0
    number = 1
    for item in assignments:
        if show_all == True or item[3] == "Pending":
            print(number, item[0], "|", item[1], "| Due:", item[2], "|", item[3])
            count = count + 1
        number = number + 1

    if count == 0:
        print("There are no pending assignments.")


def manage_assignments():
    while True:
        print("\n--- Assignment Tracker ---")
        print("1. Add assignment")
        print("2. View all assignments")
        print("3. View pending assignments")
        print("4. Mark completed")
        print("5. Search assignment")
        print("6. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            title = get_text("Assignment title: ").title()
            subject = get_text("Course / subject: ").title()
            deadline = get_text("Deadline: ")
            assignments.append([title, subject, deadline, "Pending"])
            print("Assignment added.")

        elif choice == "2":
            view_assignments(True)

        elif choice == "3":
            view_assignments(False)

        elif choice == "4":
            view_assignments(True)
            if len(assignments) > 0:
                number = get_number("Assignment number to mark complete: ", 1, len(assignments))
                assignments[number - 1][3] = "Completed"
                print("Assignment marked as completed.")

        elif choice == "5":
            if len(assignments) == 0:
                print("There are no assignments to search.")
            else:
                word = get_text("Enter assignment title or subject: ").lower()
                found = False
                number = 1
                for item in assignments:
                    if word in item[0].lower() or word in item[1].lower():
                        print(number, item[0], "|", item[1], "| Due:", item[2], "|", item[3])
                        found = True
                    number = number + 1
                if found == False:
                    print("No matching assignment was found.")
        else:
            break


def grade_point(mark):
    if mark >= 85:
        return 4.0
    elif mark >= 80:
        return 3.7
    elif mark >= 75:
        return 3.3
    elif mark >= 70:
        return 3.0
    elif mark >= 65:
        return 2.7
    elif mark >= 60:
        return 2.3
    elif mark >= 55:
        return 2.0
    elif mark >= 50:
        return 1.0
    else:
        return 0.0


def calculate_gpa():
    if len(grades) == 0:
        print("Add course marks first.")
        return 0.0

    total_quality = 0.0
    total_credits = 0
    for item in grades:
        total_quality = total_quality + item[3] * item[2]
        total_credits = total_credits + item[2]

    if total_credits == 0:
        return 0.0

    result = total_quality / total_credits
    print("Your estimated GPA is:", round(result, 2), "/ 4.00")
    return result


def manage_gpa():
    while True:
        print("\n--- GPA Calculator ---")
        print("1. Add course marks")
        print("2. View course marks")
        print("3. Calculate GPA")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            course = get_text("Course name: ").title()
            mark = get_float("Obtained percentage (0-100): ", 0)
            while mark > 100:
                print("Percentage cannot be above 100.")
                mark = get_float("Enter percentage again: ", 0)
            credit = get_number("Credit hours: ", 1, 6)
            point = grade_point(mark)
            grades.append([course, mark, credit, point])
            print("Course marks added.")

        elif choice == "2":
            if len(grades) == 0:
                print("No course marks entered.")
            else:
                number = 1
                for item in grades:
                    print(number, item[0], "| Mark:", item[1], "% | Credits:", item[2], "| GP:", item[3])
                    number = number + 1

        elif choice == "3":
            calculate_gpa()
        else:
            break


def manage_attendance():
    while True:
        print("\n--- Attendance Manager ---")
        print("1. Add attendance")
        print("2. View records")
        print("3. Course attendance summary")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            course = get_text("Course name: ").title()
            date = get_text("Date: ")
            status = get_choice("Status (P=Present, A=Absent, L=Leave): ", ["P", "A", "L"])
            attendance_records.append([course, date, status])
            print("Attendance recorded.")

        elif choice == "2":
            if len(attendance_records) == 0:
                print("No attendance records available.")
            else:
                number = 1
                for record in attendance_records:
                    print(number, record[0], "|", record[1], "|", record[2])
                    number = number + 1

        elif choice == "3":
            course = get_text("Enter course name: ").lower()
            present = 0
            absent = 0
            leave = 0
            total = 0
            for record in attendance_records:
                if record[0].lower() == course:
                    total = total + 1
                    if record[2] == "P":
                        present = present + 1
                    elif record[2] == "A":
                        absent = absent + 1
                    else:
                        leave = leave + 1

            if total == 0:
                print("No attendance records for this course.")
            else:
                percentage = present / total * 100
                print("Total classes:", total)
                print("Present:", present, "Absent:", absent, "Leave:", leave)
                print("Attendance percentage:", round(percentage, 1), "%")
                if percentage < 75:
                    print("Warning: Attendance is below 75%.")
                else:
                    print("Your attendance is at or above 75%.")
        else:
            break


def manage_exams():
    while True:
        print("\n--- Exam Planner ---")
        print("1. Add exam")
        print("2. View exams")
        print("3. Back")
        choice = get_choice("Choose: ", ["1", "2", "3"])

        if choice == "1":
            subject = get_text("Subject: ").title()
            date = get_text("Exam date: ")
            time = get_text("Exam time: ")
            venue = get_text("Room / venue: ", "Not specified")
            exam_schedule.append([subject, date, time, venue])
            print("Exam added.")

        elif choice == "2":
            if len(exam_schedule) == 0:
                print("No exams have been added.")
            else:
                number = 1
                for exam in exam_schedule:
                    print(number, exam[0], "|", exam[1], "|", exam[2], "|", exam[3])
                    number = number + 1
        else:
            break


def total_expenses():
    total = 0.0
    for expense in expenses:
        total = total + expense[2]
    return total


def manage_expenses():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Category report")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            category = get_text("Expense category: ").title()
            description = get_text("Description: ")
            amount = get_float("Amount in Rs: ", 0.01)
            expenses.append([category, description, amount])
            print("Expense recorded.")

        elif choice == "2":
            if len(expenses) == 0:
                print("No expenses recorded.")
            else:
                number = 1
                for expense in expenses:
                    print(number, expense[0], "|", expense[1], "| Rs.", round(expense[2], 2))
                    number = number + 1
                print("Total expenses: Rs.", round(total_expenses(), 2))

        elif choice == "3":
            if len(expenses) == 0:
                print("No expense data available.")
            else:
                categories = []
                for expense in expenses:
                    if expense[0] not in categories:
                        categories.append(expense[0])

                print("\n--- Category Expense Report ---")
                for category in categories:
                    category_total = 0.0
                    for expense in expenses:
                        if expense[0] == category:
                            category_total = category_total + expense[2]
                    print(category, ": Rs.", round(category_total, 2))
                print("Overall total: Rs.", round(total_expenses(), 2))
        else:
            break


def manage_events():
    while True:
        print("\n--- Campus Events ---")
        print("1. Add event")
        print("2. View events")
        print("3. Back")
        choice = get_choice("Choose: ", ["1", "2", "3"])

        if choice == "1":
            name = get_text("Event name: ")
            date = get_text("Event date: ")
            location = get_text("Location: ")
            details = get_text("Short details: ", "No details")
            campus_events.append([name, date, location, details])
            print("Event added.")

        elif choice == "2":
            if len(campus_events) == 0:
                print("No campus events added.")
            else:
                number = 1
                for event in campus_events:
                    print(number, event[0], "|", event[1], "|", event[2])
                    print(event[3])
                    number = number + 1
        else:
            break


def dashboard():
    pending, completed = summarize_counts()
    print_banner("CAMPUS BUDDY DASHBOARD")
    if student_name == "":
        print("Student: Profile not set")
    else:
        print("Student:", student_name)
    print("Classes saved:", len(timetable))
    print("Pending assignments:", pending)
    print("Completed assignments:", completed)
    print("Exams planned:", len(exam_schedule))
    print("Attendance entries:", len(attendance_records))
    print("Campus events:", len(campus_events))
    print("Total expenses: Rs.", round(total_expenses(), 2))
    if len(grades) > 0:
        calculate_gpa()
    else:
        print("GPA: Add course marks to calculate")
    print("============================================")


def manage_reports():
    while True:
        print("\n--- Reports and Sorting ---")
        print("1. Academic report")
        print("2. Sort assignments by deadline")
        print("3. Sort expenses by amount")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            print_banner("ACADEMIC REPORT")
            if student_name == "":
                print("Student: Not set")
            else:
                print("Student:", student_name)

            if len(assignments) == 0:
                print("No assignments available.")
            else:
                print("Pending assignments:")
                for item in assignments:
                    if item[3] == "Pending":
                        print("-", item[0], "(", item[1], ")")
                print("Completed assignments:")
                for item in assignments:
                    if item[3] == "Completed":
                        print("-", item[0], "(", item[1], ")")

            if len(grades) > 0:
                for grade in grades:
                    print(grade[0], ":", grade[1], "% / GP", grade[3])
                calculate_gpa()
            else:
                print("No grades entered.")
            print("=====================================")

        elif choice == "2":
            if len(assignments) < 2:
                print("Add at least two assignments before sorting.")
            else:
                for i in range(len(assignments) - 1):
                    for j in range(len(assignments) - 1 - i):
                        if assignments[j][2].lower() > assignments[j + 1][2].lower():
                            temp = assignments[j]
                            assignments[j] = assignments[j + 1]
                            assignments[j + 1] = temp
                print("Assignments sorted by deadline text.")
                view_assignments(True)

        elif choice == "3":
            if len(expenses) < 2:
                print("Add at least two expenses before sorting.")
            else:
                for i in range(len(expenses) - 1):
                    for j in range(len(expenses) - 1 - i):
                        if expenses[j][2] < expenses[j + 1][2]:
                            temp = expenses[j]
                            expenses[j] = expenses[j + 1]
                            expenses[j + 1] = temp
                print("Expenses sorted from highest to lowest.")
                print_divider()
                number = 1
                for expense in expenses:
                    print(number, expense[0], "|", expense[1], "| Rs.", round(expense[2], 2))
                    number = number + 1
                print_divider()
        else:
            break


def study_planner():
    while True:
        print("\n--- Study Planner ---")
        print("1. Add study block")
        print("2. View study blocks")
        print("3. Remove study block")
        print("4. Back")
        choice = get_choice("Choose: ", ["1", "2", "3", "4"])

        if choice == "1":
            course = get_text("Course name: ").title()
            topic = get_text("Topic to revise: ")
            hours = get_float("Planned hours: ", 0.5)
            study_blocks.append([course, topic, hours])
            print("Study block saved.")

        elif choice == "2":
            if len(study_blocks) == 0:
                print("No study blocks recorded.")
            else:
                number = 1
                for block in study_blocks:
                    print(number, block[0], "|", block[1], "|", block[2], "hrs")
                    number = number + 1

        elif choice == "3":
            if len(study_blocks) == 0:
                print("No study blocks to remove.")
            else:
                number = get_number("Study block number to remove: ", 1, len(study_blocks))
                removed = study_blocks.pop(number - 1)
                print("Removed:", removed[0])
        else:
            break


def print_banner(title):
    line = "=" * (len(title) + 8)
    print("\n" + line)
    print("    " + title)
    print(line)


def print_divider():
    print("-" * 56)


def summarize_counts():
    pending = 0
    completed = 0
    for item in assignments:
        if item[3] == "Pending":
            pending = pending + 1
        else:
            completed = completed + 1
    return pending, completed


def main():
    print("Welcome to Campus Buddy!")
    while True:
        print("\n==============================================")
        print("             CAMPUS BUDDY TOOLKIT")
        print("==============================================")
        print("1. Student Profile")
        print("2. Timetable Manager")
        print("3. Assignment Tracker")
        print("4. GPA Calculator")
        print("5. Attendance Manager")
        print("6. Exam Planner")
        print("7. Expense Tracker")
        print("8. Campus Events")
        print("9. Dashboard")
        print("10. Reports and Sorting")
        print("11. Study Planner")
        print("12. Exit")
        print("==============================================")
        choices = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
        choice = get_choice("Enter your choice: ", choices)

        if choice == "1":
            setup_profile()
        elif choice == "2":
            manage_timetable()
        elif choice == "3":
            manage_assignments()
        elif choice == "4":
            manage_gpa()
        elif choice == "5":
            manage_attendance()
        elif choice == "6":
            manage_exams()
        elif choice == "7":
            manage_expenses()
        elif choice == "8":
            manage_events()
        elif choice == "9":
            dashboard()
        elif choice == "10":
            manage_reports()
        elif choice == "11":
            study_planner()
        elif choice == "12":
            print("Thanks for using Campus Buddy. Bye!")
            break

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
