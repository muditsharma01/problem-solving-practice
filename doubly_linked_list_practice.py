class Node:

	def __init__(self,val):
		self.val = val 
		self.next = None
		self.front = None 
		self.prev = None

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
			print("DLL is empty")
			return 

		curr = self.head 
		while curr is not None:
			print(curr.val, end=" ")
			curr = curr.next
		print()

	def traverse_backward(self):
		if self.head is None:
			print("DLL is empty")
			return

		curr = self.head 
		while curr.next is not None:
			curr = curr.next 

		while curr is not None:
			print(curr.val, end=" ")
			curr = curr.prev 
		print()


dll = DoublyLinkedList()

dll.append(10)
dll.append(20)
dll.append(30)
dll.traverse_forward()
dll.traverse_backward()