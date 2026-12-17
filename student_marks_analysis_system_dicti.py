students = {}


n = int(input("Enter number of students: "))

subjects = ["hindi", "english", "maths", "science", "computer"]

for i in range(n):

	roll_no = int(input("Enter the roll number: "))
	name = input("Enter the name: ")

	marks = {}
	total = 0

	for x in subjects:
		mark = int(input(f"Enter mark for {x}: "))
		marks[x] = mark
		total+= mark 
		print("___________________")

	average_marks = total/5

	students[roll_no] = {
		"name" : name,
		"marks" : marks,
		"average" : average_marks
	}

#task - 1 display student's avaerage marks

print("\n-----------Average Marks--------------")

for roll_no, details in students.items():
	print(details["name"], " : ", details["average"])


#task - 2 Display Student with highest average

highest_average = 0
name = ""

for roll_no, details in students.items():
	if details["average"] > highest_average:
		highest_average = details["average"]
		name = details["name"]

print("-----HIGHEST AVERAGE STUDENT--------")
print(f"Name: {name}")
print(f"Average marks: {highest_average}")
print("_________________________________")


#task - 3 Display student with highest marks


for subject in subjects: 
	highest_marks = 0 
	top_student = ""
	for roll_no, details in students.items():
		if details["marks"][subject] > highest_marks:
			highest_marks = details["marks"][subject]
			top_student = details["name"]

	print("\n-----------TOPPER-------------")

	print("Name: ", top_student)
	print("Highest marks : ", highest_marks)
