"""
Write the code to generate the fibonacci number using recursion

"""


def fib(n):
    #step 1: Writing base conditions
    if n == 0:
        return 0
    if n == 1:
        return 1

    #step 2: using recursion and calling function again with different values
    return fib(n-1) + fib(n-2)



n = int(input("Enter a number: "))
print(fib(n))