class Student:
	def getDetails(self):
		self.name = input("Enter the name of the student: ")
		self.rollNumber = int(input("Enter Roll Number: "))
		self.marks = float(input("Enter marks: "))

	def displayDetails(self):
		print(f"Name: {self.name}\nRoll Number: {self.rollNumber}\nMarks: {self.marks}")

s1 = Student()
s1.getDetails()
s1.displayDetails()