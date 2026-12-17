class Date:

	# def __init__(self,day, month, year):
	# 	self.day = day
	# 	self.month = month 
	# 	self.year = year 

	def getDate(self):
		self.day = int(input("Day: (eg. 1,2,3)"))
		self.month = int(input("Month: (eg. 1,2,3)"))
		self.year = int(input("Year: (eg. 2024,2025)"))

	def displayDate(self):
		print(f"{self.day:02d} - {self.month:02d} - {self.year:02d}")

	def compareDate(self, next_year):

		if self.year < next_year.year:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is earlier than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")

		elif self.year > next_year.year:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is later than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")

		elif self.month < next_year.month:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is earlier than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")
		elif self.month > next_year.month:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is later than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")
		elif self.day < next_year.day:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is earlier than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")
		elif self.day > next_year.day:
			print(f"{self.day:02d} - {self.month:02d} - {self.year:02d} is later than {next_year.day:02d} - {next_year.month:02d} - {next_year.year:02d}")
		else:
			print("Days are equal")


d1 = Date()
d2 = Date()

print("First Date: ")
d1.getDate()
print("Second Date: ")
d2.getDate()
print("_________________\n")
d1.displayDate()
print("________________\n")

result = d1.compareDate(d2)
print(result)