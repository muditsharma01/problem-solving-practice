'''
Frog Jump – Problem Statement
A frog is standing on the first stone (index 0). You are given an array heights, where heights[i] represents the height of the i-th stone.

The frog can jump either:
- One stone ahead (i → i+1).
- Two stones ahead (i → i+2).
The energy consumed in each jump is the absolute difference between the heights of the two stones.

Task: Find the minimum total energy required for the frog to reach the last stone

'''

#Using Recursion in this one 

def frog_jump(heights, n):

    if n == 0:
        return 0

    if n == 1:
        return abs(heights[1] - heights[0])

    one_step = frog_jump(heights, n-1) + abs(heights[n] - heights[n-1])

    two_step = frog_jump(heights, n-2) + abs(heights[n] - heights[n-2])

    return min(one_step, two_step)


n = int(input("Enter the number of jumps: "))
heights = []

for i in range(n+1):
    added_height = int(input("Enter the height: "))
    heights.append(added_height)

print(frog_jump(heights, n))