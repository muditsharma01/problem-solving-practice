existing_visitors_set = {'Ramesh', 'Priya', 'Sohan', 'Anita'}


def add_visitor(existing_visitors_set):
	print(existing_visitors_set)
	new_visitor = input("Please enter the name of the visitor: ")

	if new_visitor in existing_visitors_set:
		print("Repeat Visitor")
	else:
		existing_visitors_set.add(new_visitor)
		print(f"{new_visitor} is a new visitor, Adding to the visitors list")
		print(existing_visitors_set)


def display_visitors(existing_visitors_set):
	print(existing_visitors_set)







while True:
	print("Enter which operation you want to perform: ")
	print("\n1. Add Visitors name. \n2.Display Visitors list.")

	choice = int(input("Please enter the number of the operation you want to do: "))
	if choice == 1:
		add_visitor(existing_visitors_set)
	elif choice == 2:
		display_visitors(existing_visitors_set)
	else:
		print("Invalid choice")
		break
