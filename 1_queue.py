class Queue:

	def __init__(self):
		self.queue = []

	def enqueue(self,value):
		self.queue.append(value)

	def dequeue(self):
		if len(self.queue) == 0:
			return f"Queue is empty"
		else:
			return self.queue.pop(0)

	def front(self):
		if len(self.queue) == 0:
			print("Queue is empty")
		else:
			return self.queue[0]

	def rear(self):
		if len(self.queue) == 0:
			print("Queue is empty")
		else:
			return self.queue[-1]

	def isEmpty(self):
		return len(self.queue) == 0

	def display(self):
		print(self.queue)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.front())
print(q.rear())
print(q.dequeue())
print(q.isEmpty())
q.display()