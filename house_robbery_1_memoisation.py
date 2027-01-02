values = []

def house_robbery(index,dp):
    if index == 0:
        return values[0]

    if index == 1:
        return max(values[0], values[1])

    if dp[index] != -1:
        return dp[index]

    dp[index] = max(values[index] + house_robbery(index-2,dp) , house_robbery(index-1,dp))

    return dp[index]


index = int(input("Enter the number of values: "))
for _ in range(0,index):
    value = int(input("Enter the number: "))
    values.append(value)

dp = [-1] * index

print(house_robbery(index-1,dp))