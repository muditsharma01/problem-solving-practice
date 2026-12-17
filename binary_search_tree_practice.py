class Node:

	def __init__(self,val):
		self.val = val 
		self.left = None 
		self.right = None 


def insert(root,val):

	if root is None:
		return Node(val)

	if val < root.val:
		root.left = insert(root.left, val)

	if val > root.val:
		root.right = insert(root.right, val)

	return root

def search(root,val):

	if root is None:
		return False

	if root.val == val:
		return True
	if root.val < val:
		return search(root.right, val)
	if root.val > val:
		return search(root.left,val)

def deletion(root,val):

	if root is None:
		return None
	if val < root.val:
		root.left = delete(root.left,val)
	elif val > root.val:
		root.right = delete(root.right,val)
	else:
		if root.left is None and root.right is None:
			return None 
		elif root.left is None:
			return root.right 
		elif root.right is None:
			return root.left 
		else:
			node_return = root.right
			while node_return.left is not None:
				node_return = node_return.left



root = None

root = insert(root, 40)
root = insert(root, 20)
root = insert(root, 60)
root = insert(root, 10)
root = insert(root, 30)

print(search(root, 30))
print(search(root, 50))