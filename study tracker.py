from datetime import datetime
# Store subjects
subjects = []
# Add subject
def add_subject():
    name = input("Enter subject name: ")
    exam_date = input("Enter exam date (YYYY-MM-DD): ")
    difficulty = int(input("Difficulty (1-Easy to 5-Hard): "))

    subjects.append({
        "name": name,
        "exam_date": exam_date,
        "difficulty": difficulty,
        "status": "Pending"
    })

    print("✅ Subject added!")

# Calculate priority
def calculate_priority():
    today = datetime.today()

    for sub in subjects:
        exam = datetime.strptime(sub["exam_date"], "%Y-%m-%d")
        days_left = (exam - today).days

        if days_left <= 0:
            priority = 999  # urgent
        else:
            priority = (1 / days_left) + sub["difficulty"]

        sub["priority"] = priority

# Generate study plan
def generate_plan():
    if not subjects:
        print("No subjects added.")
        return

    hours = int(input("Enter study hours per day: "))

    calculate_priority()

    # Sort by priority (high to low)
    sorted_subjects = sorted(subjects, key=lambda x: x["priority"], reverse=True)

    total_priority = sum(sub["priority"] for sub in sorted_subjects)

    print("\n📚 Daily Study Plan:")
    for sub in sorted_subjects:
        allocated_time = (sub["priority"] / total_priority) * hours
        print(f"{sub['name']} → {round(allocated_time, 2)} hours")

# Generate timetable
def generate_timetable():
    if not subjects:
        print("No subjects added.")
        return

    hours = int(input("Enter study hours per day: "))
    start_hour = 9  # start from 9 AM

    calculate_priority()
    sorted_subjects = sorted(subjects, key=lambda x: x["priority"], reverse=True)

    total_priority = sum(sub["priority"] for sub in sorted_subjects)

    print("\n🕒 Time Table:")
    current_time = start_hour

    for sub in sorted_subjects:
        allocated_time = (sub["priority"] / total_priority) * hours
        end_time = current_time + allocated_time

        print(f"{round(current_time,1)} - {round(end_time,1)} : {sub['name']}")
        current_time = end_time

# Track progress
def update_progress():
    if not subjects:
        print("No subjects added.")
        return

    print("\nSubjects:")
    for i, sub in enumerate(subjects, 1):
        print(f"{i}. {sub['name']} - {sub['status']}")

    choice = int(input("Mark which subject completed (number): "))
    subjects[choice - 1]["status"] = "Completed"

    print("✅ Updated!")

# View subjects
def view_subjects():
    if not subjects:
        print("No subjects added.")
        return

    print("\n📖 Subjects:")
    for sub in subjects:
        print(f"{sub['name']} | Exam: {sub['exam_date']} | Status: {sub['status']}")

# Main menu
def main():
    while True:
        print("\n===== Study Planner =====")
        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Generate Study Plan")
        print("4. Generate Time Table")
        print("5. Update Progress")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_subject()
        elif choice == "2":
            view_subjects()
        elif choice == "3":
            generate_plan()
        elif choice == "4":
            generate_timetable()
        elif choice == "5":
            update_progress()
        elif choice == "6":
            print("Good luck with your studies! 📚")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()