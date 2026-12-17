class Stack:

	def __init__(self):
		self.stack = []

	def push(self,char):
		self.stack.append(char)

	def pop(self):
		self.stack.pop()

	def reversed_stack(self):
		reversed = ""
		while len(self.stack)!= 0:
			reversed +=self.stack.pop()

		print(reversed)



s = Stack()
s.push('P')
s.push('Y')
s.push('T')
s.push('H')
s.push('O')
s.push('N')
s.pop()
s.reversed_stack()

