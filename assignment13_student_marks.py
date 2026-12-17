marks = [40,56,78,97,52,45,80]


def calculate_average(marks):
    sum_marks = 0 
    for x in marks:
        sum_marks+=x

    average = sum_marks/len(marks)
    print("Average marks:", average)


def find_highest(marks):
    max = 0
    for x in marks:
        if x> max:
            max = x 
    print("Maximum marks are:", max)


def sort_marks(marks):
    marks.sort()
    print("Marks in ascending order:", marks)


def student_marks_analysis(marks):
    calculate_average(marks)
    find_highest(marks)
    sort_marks(marks)


print("Welcome to Student Marks Analysis Tool...")
print("\nStudent Marks:", marks)

student_marks_analysis(marks)