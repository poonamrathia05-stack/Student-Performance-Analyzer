import os
import pandas as pd

DATA_FILE = "data/students.csv"
REPORT_FILE = "reports/performance_report.csv"
SUBJECTS = ["Math", "Science", "English", "Computer", "Social Studies"]
COLUMNS = ["Student_ID", "Name"] + SUBJECTS


def prepare_data():
    """Create folders and sample student data on the first run."""
    os.makedirs("data", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        sample = [
            ["ST001", "Aarav", 88, 92, 79, 95, 84],
            ["ST002", "Diya", 76, 81, 89, 90, 78],
            ["ST003", "Kabir", 55, 62, 70, 68, 60],
            ["ST004", "Meera", 95, 91, 94, 98, 96],
            ["ST005", "Rohan", 42, 48, 51, 57, 45],
            ["ST006", "Anaya", 67, 73, 71, 80, 75],
            ["ST007", "Ishaan", 32, 45, 39, 50, 41],
            ["ST008", "Sara", 84, 87, 90, 86, 89],
        ]
        pd.DataFrame(sample, columns=COLUMNS).to_csv(DATA_FILE, index=False)


def load_students():
    """Load records and check that the input data is valid."""
    try:
        df = pd.read_csv(DATA_FILE)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        print("Student data file is missing or empty.")
        return None

    missing = [col for col in COLUMNS if col not in df.columns]
    if missing:
        print("Missing columns:", ", ".join(missing))
        return None
    if df.empty:
        print("No student records available.")
        return None

    for subject in SUBJECTS:
        df[subject] = pd.to_numeric(df[subject], errors="coerce")

    if df[COLUMNS].isnull().any().any():
        print("Invalid or missing data found. Check data/students.csv.")
        return None
    if ((df[SUBJECTS] < 0) | (df[SUBJECTS] > 100)).any().any():
        print("Marks must be between 0 and 100.")
        return None
    if df["Student_ID"].duplicated().any():
        print("Student IDs must be unique.")
        return None
    return df


def calculate_results(df):
    """Calculate total, percentage, grade, and pass status."""
    result = df.copy()
    result["Total"] = result[SUBJECTS].sum(axis=1)
    result["Percentage"] = (result["Total"] / (len(SUBJECTS) * 100) * 100).round(2)

    def grade(percent):
        if percent >= 90: return "A+"
        if percent >= 80: return "A"
        if percent >= 70: return "B"
        if percent >= 60: return "C"
        if percent >= 50: return "D"
        if percent >= 40: return "E"
        return "F"

    result["Grade"] = result["Percentage"].apply(grade)
    # Pass requires at least 33 marks in every subject.
    result["Result"] = result[SUBJECTS].ge(33).all(axis=1).map(
        {True: "Pass", False: "Needs Improvement"}
    )
    return result


def view_results(result):
    cols = ["Student_ID", "Name", "Total", "Percentage", "Grade", "Result"]
    print("\n--- Student Results ---")
    print(result[cols].to_string(index=False))


def show_topper(result):
    topper = result.loc[result["Percentage"].idxmax()]
    print("\n--- Top Performer ---")
    print(f"Name: {topper['Name']} | ID: {topper['Student_ID']}")
    print(f"Percentage: {topper['Percentage']:.2f}% | Grade: {topper['Grade']}")


def subject_analysis(result):
    averages = result[SUBJECTS].mean().round(2)
    print("\n--- Subject-wise Class Average ---")
    for subject, average in averages.items():
        print(f"{subject:<18} {average:.2f}/100")
    print(f"Highest average: {averages.idxmax()}")
    print(f"Lowest average : {averages.idxmin()}")


def search_student(result):
    query = input("Enter student name or ID: ").strip().lower()
    matches = result[
        result["Name"].astype(str).str.lower().str.contains(query, na=False)
        | result["Student_ID"].astype(str).str.lower().str.contains(query, na=False)
    ]
    if matches.empty:
        print("Student not found.")
    else:
        print(matches.to_string(index=False))


def class_summary(result):
    print("\n--- Class Summary ---")
    print(f"Students             : {len(result)}")
    print(f"Class average        : {result['Percentage'].mean():.2f}%")
    print(f"Highest percentage   : {result['Percentage'].max():.2f}%")
    print(f"Lowest percentage    : {result['Percentage'].min():.2f}%")
    print(f"Passed               : {(result['Result'] == 'Pass').sum()}")
    print(f"Needs improvement    : {(result['Result'] != 'Pass').sum()}")


def export_report(result):
    result.to_csv(REPORT_FILE, index=False)
    print(f"Report saved to {REPORT_FILE}")


def main():
    prepare_data()
    while True:
        print("\n====== STUDENT PERFORMANCE ANALYZER ======")
        print("1. View all student results")
        print("2. View top performer")
        print("3. Subject-wise analysis")
        print("4. Search student")
        print("5. Class summary")
        print("6. Export report to CSV")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Thank you for using Student Performance Analyzer!")
            break

        df = load_students()
        if df is None:
            continue
        result = calculate_results(df)

        actions = {
            "1": view_results,
            "2": show_topper,
            "3": subject_analysis,
            "4": search_student,
            "5": class_summary,
            "6": export_report,
        }
        if choice in actions:
            actions[choice](result)
        else:
            print("Invalid option. Please choose 1 to 7.")


if __name__ == "__main__":
    main()
