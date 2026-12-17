employees = {}

n = int(input("Enter the number of employees: "))

for i in range(n):
	emp_id = int(input("Employee ID: "))
	name  = input("Name: ")
	dept = input("Department: ")
	salary = int(input("Salary: "))
	print("___________________")

	employees[emp_id] = {
		"name": name,
		"dept" : dept,
		"salary" : salary
	}

#Display Employees:

print("\n----------EMPLOYEES LIST----------\n")
for emp_id, details in employees.items():
	print(emp_id, " : ", details["name"])


#Department wise salary 
print("\n-------DEPARTMENT WISE SALARY-----------\n")

dept_salary = {}
dept_count = {}

for emp_id, details in employees.items():

	dept = details["dept"]
	salary = details["salary"]

	if dept in dept_salary:
		dept_salary[dept] += salary 
		dept_count[dept]+=1
	else:
		dept_salary[dept] = salary 
		dept_count[dept] = 1

average_salary =  {}

for dept, total in dept_salary.items():
	average_salary[dept] = total/dept_count[dept]

for dept, avg in average_salary.items():
	print(dept," : ", avg)

#Highest Salary

print("\n-------HIGHEST SALARY-----------\n")

highest_salary = 0
salaried_name = ""

for emp_id,details in employees.items():
	if details["salary"] > highest_salary:
		highest_salary = details["salary"]
		salaried_name =  details["name"]

print("Highest Salary is of: ", salaried_name)
print("Highest salary is: ", highest_salary)
