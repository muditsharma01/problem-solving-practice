class Node:

	def __init__(self,val):
		self.val = val 
		self.next = None 

class SinglyLinkedList:

	def __init__(self):
		self.head = None 


	def append(self,data):
		new_node = Node(data)


		if self.head is None:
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
				print(curr.val,end=" ")
				curr = curr.next 
			print()

	def reversing_list(self):
		temp = self.head
		prev = None 

		while temp is not None:
			front = temp.next 
			temp.next = prev 
			prev = temp 
			temp = front 
		self.head = prev 


s = SinglyLinkedList()
s.append(10)
s.append(20)
s.append(30)
s.traverse()


