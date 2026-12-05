from pathlib import Path
import sys
import csv
import statistics

def main():
    if len(sys.argv) == 1:
        print("Too Few Command Line Arguments")
        sys.exit()
    elif len(sys.argv) == 2:
        filename = sys.argv[1]
    elif len(sys.argv) > 2:
        print("Too Many Arguments")
        sys.exit()

    if filename.endswith(".csv"):
        pass
    else:
        print("Not a CSV file")
        sys.exit()
    try:
        students = load_students(filename)
    except FileNotFoundError:
        print("file does not exist")
        sys.exit()
    
    if not students:
        print("No Valid Students Record Found")
        sys.exit()
    try:
        write_report(students)
        print("Report Saved Successfully")
    except OSError:
        print("Report Could Not Be saved")

    mean, median, highest, lowest = calculate_statistics(students)
    print(f"Number Of Students: {len(students)}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"{highest['name']} is the highest with score of {highest['score']}")
    print(f"{lowest['name']} is the lowest with score of {lowest['score']}")
    

def letter(score):
    if score >= 90 and score <= 100:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    return grade

def load_students(filename):
    students = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for student in reader:
            try:
                student["score"] = int(student["score"]) 
                student["grade"] = letter(student["score"])
                students.append(student)
            except ValueError:
                print(f"Skipping {student['name']}: Score '{student['score']}' is not a number")
                continue

    return students


def calculate_statistics(students):
    scores = []
    for student in students:
        scores.append(student["score"])
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)
    max_score = max(students, key= lambda s: s["score"])
    min_score = min(students, key= lambda s: s["score"])
    return mean_score, median_score, max_score, min_score

def write_report(students):
    sorted_students = sorted(students, key= lambda s: s["score"], reverse = True)
    with open("gradebook/report.txt", "w") as file:
        for student in sorted_students:
            file.write(f"{student['name']} | {student['course']} | {student['score']} | {student['grade']}" + "\n")


if __name__ == "__main__":
    main()


