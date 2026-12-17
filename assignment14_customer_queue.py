available_queue = ["Rahul", "Abhishek", "Uday", "Neha", "Simran", "Sunil"]


def show_queue(available_queue):
	print("Customer in queue currently: ")
	print(available_queue)

def add_new_customer(available_queue):
	add_customer = input("Please enter the name of the customer to add in last: ")
	available_queue.append(add_customer)
	print(available_queue)

def remove_served_customer(available_queue):
	confirm = int(input("Is the first customer served and ready to remove? \n1. Yes \n2. No\n"))
	if confirm == 1:
		available_queue.remove(available_queue[0])
	else:
		print("Please serve the first customer")
	print(available_queue)

while True:
	print("choose which operation you want to perform: ")
	print("\n1. See the customer queue. \n2. Add a new customer in the last. \n3. Remove the first customer if served.")

	choice = int(input("Enter the choice: "))
	if choice==1:
		show_queue(available_queue)
	elif choice == 2:
		add_new_customer(available_queue)
	elif choice == 3:
		remove_served_customer(available_queue)
	else:
		print("Invalid choice")




