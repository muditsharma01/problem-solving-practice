class Node:

	def __init__(self,val):
		self.val = val 
		self.prev = None 
		self.next = None 

class DoublyLinkedList:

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
			new_node.prev = curr

	def traverse_forward(self):

		if self.head is None:
			print("DLL Is Empty")
			return

		curr = self.head
  

		while curr is not None:
			print(curr.val, end =" ")
			curr = curr.next
		print()

	def traverse_backwards(self):

		if self.head is None:
			print("DLL Is Empty")
			return  

		curr = self.head 

		while curr.next is not None:
			curr = curr.next #Return last node 

		while curr is not None:
			print(curr.val, end =" ")
			curr = curr.prev 

		print()

	def insert_beginning(self, data):
	    new_node = Node(data)

	    new_node.next = self.head

	    if self.head is not None:
	        self.head.prev = new_node

	    self.head = new_node

	def insert_at_specific_pos(self,data,pos):

		new_node = Node(data)
		curr = self.head 
		count = 1 

		while count < pos - 1:
			curr = curr.next 
			count+=1

		new_node.next = curr.next 
		new_node.prev = curr 

		curr.next.prev = new_node
		curr.next = new_node 

dll = DoublyLinkedList()

dll.append(10)
dll.append(20)
dll.append(30)
dll.traverse_forward()
dll.traverse_backwards()
dll.insert_beginning(5)
dll.traverse_forward()
dll.insert_at_specific_pos(25,3)
dll.traverse_forward()
