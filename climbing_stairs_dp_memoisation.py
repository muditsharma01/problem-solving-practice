
def climbing_stairs(n,dp):

    if n == 1:
        return 1
    if n == 2:
        return 2

    if dp[n]!= -1:
        return dp[n]

    dp[n] = climbing_stairs(n-1,dp) + climbing_stairs(n-2,dp)

    return dp[n]



n = int(input("Enter the number of stairs to check: "))
dp = [-1] * (n+1)

print(climbing_stairs(n,dp))