

def climbing_stairs(n):

    if n == 1:
        return 1
    if n == 2:
        return 2

    prev1 = 2
    prev2 = 1

    for i in range(3,n+1):
        current = prev1 + prev2

        prev2 = prev1 
        prev1 = current 

    return prev1










n = int(input("Enter number of stairs: "))
print(climbing_stairs(n))