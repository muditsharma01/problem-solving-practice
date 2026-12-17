class Employee:


	def getDetails(self):
		self.id = int(input("Enter your ID number: "))
		self.name = input("Enter the name: ")
		self.basicSalary = float(input("Enter your base Salary: "))
		self.allowances = float(input("Enter your allowances: "))

	def calculate_salary(self):
		total_salary = self.basicSalary + self.allowances
		print("Your Total Salary is: ", total_salary)
		print("____________________________________")

	def displayDetails(self):
		print("ID Number: ", self.id)
		print("Name: ", self.name)
		print("Basic Salary: ", self.basicSalary)
		print("Allowances: ", self.allowances)
		print("Total salary: ", self.basicSalary+self.allowances)


e1 = Employee()
e1.getDetails()
e1.calculate_salary()
e1.displayDetails()