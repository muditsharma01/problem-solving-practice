class Stack:

	def __init__(self):
		self.stack = []
		self.arr = []

	def push(self,value):
		self.arr.append(value)

	def next_great_element(self):

	    result = [-1] * len(self.arr)

	    for i in range(len(self.arr)-1, -1, -1):

	        while len(self.stack) != 0 and self.stack[-1] <= self.arr[i]:
	            self.stack.pop()

	        if len(self.stack) != 0:
	            result[i] = self.stack[-1]

	        self.stack.append(self.arr[i])

	    return result


s=  Stack()
s.push(4)
s.push(5)
s.push(2)
s.push(10)
s.push(8)
print(s.next_great_element())

