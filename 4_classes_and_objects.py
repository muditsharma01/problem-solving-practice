class Complex:

	def __init__(self,real,imag):
		self.real = real
		self.imag = imag

	def add_complex(self,*args):
		for i in args:
			self.real+=i.real 
			self.imag+=i.imag

		print("The sum is: ",self.real,"+",self.imag,"i")



c1 = Complex(3,2)
c2 = Complex(4,3)

c1.add_complex(c2)