import csv
import statistics as stats
with open("exercises/scores/scores.csv", "r") as file:
    reader = csv.DictReader(file)
    students = []
    student_score = []
    for student in reader:
        students.append(student)
    

        student_score.append(int(student["score"]))
    
   
    average = stats.mean(student_score)
    middle_score = stats.median(student_score)
    highest_score = max(student_score)
    lowest_score = min(student_score)
    highest_student = max(students, key= lambda s: int(s["score"]))
    lowest_student= min(students, key= lambda s: int(s["score"]))

    print("STUDENT PERFORMANCE REPORT")

    print("==========================")
    print(f"Average Score: {average}")
    print(f"Middle Score: {middle_score}")
    print(f'Highest Student is: {highest_student["name"]} : {highest_student["score"]}')

    print(f'Lowest Student is: {lowest_student["name"]} : {lowest_student["score"]}')
    
