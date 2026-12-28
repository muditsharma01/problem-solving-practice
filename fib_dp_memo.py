'''
Write the program to generate the fibonacci number in dynamic programming 
'''

def fib(n,dp):

    #step 1: Base condition
    if n == 0:
        return 0
    if n == 1:
        return 1

    #step 2: check if we have calculated the value before or not. 
    if dp[n] != -1:
        return dp[n]

    #step 3: storing the value the stored value of n in dp[n]
    dp[n] = fib(n-1,dp) + fib(n-2,dp)

    return dp[n]


n = int(input("Enter the number: {}"))
dp = [-1] * (n+1)
dp[0] = 0
dp[1] = 1



print(fib(n,dp))