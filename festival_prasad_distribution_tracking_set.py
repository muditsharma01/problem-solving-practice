prasad_reciever_set = {"Lakshmi", "Anand", "Ravi", "Sunita"}

name = input("Enter devotee name: ")

if name in prasad_reciever_set:
	print(f"{name} has already recieved Prasad.")
else:
	print(f"Prasad given to {name}, added in list")