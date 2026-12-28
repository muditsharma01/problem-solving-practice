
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

def knapsack(weights, values, capacity, n, dp):
    #step 1 : Base condition:
    if n == 0 or capacity == 0:
        return 0

    #step 2 : If dp[n][capacity] is equal to -1 which means it's yet to be calculated, if not the answer is already there. 
    if dp[n][capacity] != -1:
        return dp[n][capacity]

    #step 3: check the current item fits or not in the sack:
    if weights[n-1]> capacity:
        dp[n][capacity] = knapsack(weights, values, capacity, n-1, dp)

    else:
        include = values[n-1] + knapsack(weights, values, capacity-weights[n-1], n-1, dp)

        exclude = knapsack(weights,values,capacity, n-1, dp)

        dp[n][capacity] = max(include,exclude)
    return dp[n][capacity] 


weights = [2, 3, 4, 5]
values = [100, 200, 300, 400]
capacity = 7
n = len(weights)


dp =[[-1 for _ in range(capacity+1)] for _ in range(n+1)]
print(knapsack(weights, values, 7, n,dp))




