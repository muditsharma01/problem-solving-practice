class Student:

	def getDetails(self):
		self.rollNumber = int(input("Enter Roll Number: "))
		self.name = input("Enter name: ")
		self.marks =[]

		for i in range(5):
			mark = int(input("Enter Marks: "))
			self.marks.append(mark)



	def calculateTotal(self):
		self.total = 0
		for i in range(len(self.marks)):
			self.total+=self.marks[i]

	def calculateGrade(self):
		if self.total >= 90 and self.total <=100:
			print("Grade: A")
		elif self.total >=75 and self.total <=89:
			print("Grade: B")
		elif self.total >= 60 and self.total <=74:
			print("Grade: C")
		elif self.total < 60:
			print("Grade: D")
		else:
			print("Invalid marks total")



s1 = Student()

s1.getDetails()
print("_________________\n")
s1.calculateTotal()
print("_________________\n")
s1.calculateGrade()