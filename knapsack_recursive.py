
# We are going to solve 0/1 knapsack problem with recursive approach
# Time complexity of this will be 2**n which is an exponential time complexity
# and not good for our program

'''
Problem statement:
A thief enters a shop where several valuable items are available. Each item has a specific weight and value.
The thief has a bag (knapsack) that can carry a maximum weight of W kilograms.
The thief wants to steal items in such a way that the total value of the stolen items is maximum, without exceeding the maximum weight capacity of the bag.

However, there is one condition:
The thief can either take an entire item or leave it behind. He cannot take a fraction of an item.
'''

def knapsack_recursive(weights, values, capacity, n):

    # Base condition:
    # This condition will run when the thief has 0 capacity
    # or when there are no items left in the shop.
    if n == 0 or capacity == 0:
        return 0

    # If the weight of the current item is greater than the remaining capacity,
    # we cannot include this item, so we move to the previous item.
    if weights[n-1] > capacity:
        return knapsack_recursive(weights, values, capacity, n-1)

    # Include the current item:
    # Add its value and reduce the remaining capacity by its weight.
    # We also decrease n because each item can only be selected once.
    include = values[n-1] + knapsack_recursive(
        weights, values, capacity - weights[n-1], n-1
    )

    # Exclude the current item:
    # Do not add its value and move to the previous item.
    exclude = knapsack_recursive(weights, values, capacity, n-1)

    # Return whichever option gives us the maximum value.
    return max(include, exclude)


weights = [2, 3, 4, 5]
values = [100, 200, 300, 400]
capacity = 7
n = 4

print(knapsack_recursive(weights, values, 7, 4))




