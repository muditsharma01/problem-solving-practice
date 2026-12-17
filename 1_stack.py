class Stack:

	def __init__(self):
		self.stack = []

	def push(self,value):
		self.stack.append(value)

	def pop(self):
		if self.stack == []:
			print("Stack is empty")
		else:
			return self.stack.pop()

	def peek(self):
		if self.stack == []:
			print("Stack is empty, nothing to peek")
		else:
			return self.stack[-1]

	def isEmpty(self):
		return len(self.stack)==0

	def display(self):
		print(self.stack)

s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.pop()
s.push(40)
print(s.peek())
print(s.isEmpty())
s.display()