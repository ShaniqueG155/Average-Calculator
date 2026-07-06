def enter_grades():
    subjects = []
    grades = []

    while True:
        subject = input("Enter subject name or type 'exit' to finish: ").strip()
        if subject.lower() == "exit":
            break
        if subject == "":
            print("Subject title cannot be empty.")
            continue

        while True:
            try:
                grade = float(input("Enter grade between 0 and 10: "))
                if 0 <= grade <= 10:
                    break
                else:
                    print("Error: Grade must be between 0 and 10.")
            except ValueError:
                print("Error: Please enter a valid number.")
                
        subjects.append(subject)
        grades.append(grade)
       
        choice = input("Do you want to enter another subject? (y/n): ").strip().lower()
        if choice == "n":
            break
    return subjects, grades

def calculate_average(grades):
    if len(grades) == 0:
        return 0

    return sum(grades) / len(grades)

def determine_status(grades, threshold=5.0):
    passed = []
    failed = []

    for index, grade in enumerate(grades):
        if grade >= threshold:
            passed.append(index)
        else:
            failed.append(index)
    return passed, failed

def find_extremes(grades):

    if len(grades) == 0:
        return None, None

    highest_index = grades.index(max(grades))
    lowest_index = grades.index(min(grades))

    return highest_index, lowest_index

def main():

    subjects, grades = enter_grades()
    if len(subjects) == 0:
        print("\nNo subjects were entered.")
        print("Goodbye!")
        return

    average = calculate_average(grades)
    passed_indices, failed_indices = determine_status(grades)
    highest_index, lowest_index = find_extremes(grades)

    print("\n========== SUMMARY ==========")

    print("\nSubjects and Grades:")
    for index in range(len(subjects)):
        print(f"{subjects[index]}: {grades[index]:.2f}")

    print(f"\nOverall Average: {average:.2f}")
    print("\nPassed Subjects:")

    if len(passed_indices) > 0:
        for index in passed_indices:
            print(f"{subjects[index]}: {grades[index]:.2f}")
    else:
        print("No passed subjects.")
    print("\nFailed Subjects:")

    if len(failed_indices) > 0:
        for index in failed_indices:
            print(f"{subjects[index]}: {grades[index]:.2f}")
    else:
        print("No failed subjects.")
    print(f"\nHighest Grade: {subjects[highest_index]} - {grades[highest_index]:.2f}")
    print(f"Lowest Grade: {subjects[lowest_index]} - {grades[lowest_index]:.2f}")
    print("\nThank you for using the Average Calculator. Goodbye!")

if __name__ == "__main__":
    main()
