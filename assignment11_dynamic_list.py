available_items = ['Apples', 'Banana', 'oranges', 'Milk', 'Bread']


def add_items(available_items):
    print(available_items)
    item = input("Add which item you want to add: ")
    available_items.append(item)
    print("Updated list:", available_items)


def delete_items(available_items):
    print(available_items)
    delete_item = input("Choose which item you want to remove: ")

    if delete_item in available_items:
        available_items.remove(delete_item)
        print("Item removed successfully")
    else:
        print("Item not found in the list")

    print("Updated list:", available_items)


def check_available_item(available_items):
    find_item = input("Tell us which item you are trying to find: ")

    if find_item in available_items:
        print("Available in stock")
    else:
        print("Not available in stock")


print("Welcome to the store")
print("Menu\n1. Add new items in list\n2. Remove item from the list\n3. Check available stock")

choice = int(input("Enter which operation you want to perform: "))

if choice == 1:
    add_items(available_items)
elif choice == 2:
    delete_items(available_items)
elif choice == 3:
    check_available_item(available_items)
else:
    print("Invalid choice")