from collections import deque

class Queue:

	def __init__(self):
		self.queue = deque()

	def enqueue_element(self,value):
		self.queue.append(value)

	def deque_element(self): #Delete value from front -> popleft()
		if len(self.queue) == 0:
			return "Queue is Empty"
		else: 
			x = self.queue.popleft()
			return x

	def front(self):
		if len(self.queue) == 0:
			return "Queue is Empty"
		else: 
			return self.queue[0]

	def rear(self):
		if len(self.queue) == 0:
			return "Queue is Empty"
		else: 
			return self.queue[len(self.queue)-1]


	def isEmpty(self):
		return len(self.queue) == 0

	def display(self):
		return self.queue


q = Queue()

q.enqueue_element(10)
q.enqueue_element(20)
q.enqueue_element(30)


print(q.front())
print(q.rear())
print(q.isEmpty())
print(q.display())