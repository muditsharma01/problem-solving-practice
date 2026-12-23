from collections import deque

class Node:

	def __init__(self,val):
		self.val = val 
		self.left = None 
		self.right = None 

def create_tree():
	val = int(input("Enter the value (-1 for no node): "))

	if val == -1:
		return None

	root = Node(val)

	print("Enter left child node of ", val)
	root.left = create_tree()

	print("Enter right child node of ", val)
	root.right = create_tree()

	return root 

def preorder(root):

	if root is None:
		return 

	print(root.val, end=" ")

	preorder(root.left)
	preorder(root.right)


def postorder(root):
	if root is None:
		return  

	postorder(root.left)
	postorder(root.right)
	print(root.val,end=" ")


def inorder(root):

	if root is None:
		return 

	inorder(root.left)
	print(root.val,end=" ")
	inorder(root.right)

def level_order(root):

	result = []
	queue = deque()
	queue.append(root)

	while len(queue)!=0:
		e = queue.popleft()
		result.append(e.val)

		if e.left is not None:
			queue.append(e.left)
		if e.right is not None:
			queue.append(e.right)

	return result

def height_of_tree(root):

	if root is None:
		return 0

	queue = deque()
	queue.append(root)

	height = 0 

	while len(queue)!=0:
		size = len(queue)

		for i in range(size):
			e = queue.popleft()
			if e.left is not None:
				queue.append(e.left)
			if e.right is not None:
				queue.append(e.right)
		height+=1

	return height

def height(root):

	if root is None:
		return 0 
	left_height = height(root.left)
	right_height = height(root.right)

	return 1 + max(left_height,right_height)





# root = Node(15)
# root.left = Node(10)
# root.right = Node(25)
# root.left.left = Node(5)
# root.left.right = Node(12)
# root.right.left = Node(20)
# root.right.right = Node(30)

# print(root.right.right.val)
# print(root.left.right.val)

root = create_tree()
print("Preorder Traversal:")
preorder(root)
print("\nHeight of Tree:", height_of_tree(root))
print("\nRecursive height of tree is: ", height(root))