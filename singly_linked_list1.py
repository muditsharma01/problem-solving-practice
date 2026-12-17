class Node:

	def __init__(self,val):
		self.val = val 
		self.next = None

class SingleLinkedList:

	def __init__(self):
		self.head = None

	

	def append(self,data):
		new_node = Node(data)

		if self.head == None:
			self.head = new_node
		else:
			curr = self.head
			while curr.next is not None:
				curr = curr.next  
			curr.next = new_node

	def traverse(self):

		if self.head == None:
			print("SLL is empty")
		else:
			curr = self.head
			while curr is not None:
				print(curr.val, end=" ")
				curr = curr.next 
			print()

	def insert_beginning(self,data):
		new_node = Node(data)
		new_node.next = self.head 
		self.head = new_node

	def insert_at_specific(self,data,pos):

		new_node = Node(data)
		curr = self.head
		count = 1

		while count< pos - 1:
			curr = curr.next 
			count+=1

		new_node.next = curr.next 
		curr.next = new_node

	def delete_beginning(self):

		if self.head == None:
			print("SLL is empty")
		else:
			self.head = self.head.next 

	def delete_at_specific(self,pos):

		curr = self.head 
		count = 1

		while count < pos -1 :
			curr = curr.next 
			count+=1
		curr.next = curr.next.next

	def delete_at_last(self):
		if self.head is None:
			print("SSL is empty")
			return  
		if self.head.next is None:
			self.head = None 
			return  

		curr = self.head 
		while curr.next.next is not None:
			curr = curr.next 
		curr.next = None

	def search_element(self,target):
		if self.head is None:
			print("SSL is empty, Nothing to search")
			return -1 

		curr = self.head 

		while curr is not None:
			if curr.val == target:
				return True 
			curr = curr.next 
		return False

	def list_length(self):
		count = 0
		if self.head is None:
			return 0 
		else:
			curr = self.head
			while curr is not None:
				count+=1
				curr = curr.next 
			return count

	def reversing_list(self):
		temp = self.head
		prev = None 

		while temp is not None:
			front = temp.next 
			temp.next = prev 
			prev = temp
			temp = front
		self.head = prev

s = SingleLinkedList()
s.append(10)
s.append(20)
s.append(30)
s.append(40)
s.traverse()
s.insert_beginning(5)
s.traverse()
s.delete_beginning()
s.traverse()
s.traverse()
s.delete_at_last()
s.traverse()
print(s.search_element(30))
print(s.list_length())
s.reversing_list()
s.traverse()