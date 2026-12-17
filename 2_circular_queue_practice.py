class CircularQueue:

    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1


    def enqueue(self,value):

    	#check if the queue is full

    	if(self.rear + 1) % capacity  == self.front:
    		print("Queue is full")
    		return 
		if self.front == -1:
			self.front = 0
			self.rear = 0

		else:
			self.rear = (self.rear + 1) % self.capacity

		self.queue[self.rear] = value
	