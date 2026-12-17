student_grade ={}

n = int(input("How many students are there: "))

for i in range(n):
	name = input(f"\nEnter name of {i+1} student: ")
	marks = int(input(f"Enter marks of {i+1} student: "))
	student_grade[name] = marks 

for y,x in student_grade.items():
	if x>=90 and x<=100:
		grade = 'A'
	elif x>=80 and x<=89:
		grade = 'B'
	elif x>=70 and x<=79:
		grade = 'C'
	elif x>=60 and x<=69:
		grade = 'D'
	elif x<=60:
		grade = 'F'
	else:
		print("Invalid Marks..")

	student_grade[y] = {
		"marks" : marks,
		"grade" : grade
	}

for key,value in student_grade.items():
	print(key," : ", value)


