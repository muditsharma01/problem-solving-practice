employee = {}

n = int(input("Enter the number of employees: "))

for i in range(n):
	name = input("Enter name: ")
	salary = int(input("Enter salary: "))
	employee[name] = salary

max_salary = 0
name_max = ""

for name,salary in employee.items():
	if salary > max_salary:
		max_salary = salary 
		name_max = name

	employee[name] = max


print("Highest Salaried employee is: ", name_max)
print(f"Salary of {name_max} is: {max_salary}")


