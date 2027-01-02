
houses = []

def house_robbery(index):

    dp = [0] * index

    if index == 0:
        return 0

    dp[0] = houses[0]

    if index == 1:
        return dp[0]

    dp[1] = max(houses[0], houses[1])

    for i in range(2, index):
        dp[i] = max(houses[i] + dp[i-2],dp[i-1])

    return dp[index-1]


index = int(input("Enter the number of houses: "))

for _ in range(index):
    house = int(input("Enter the house value: "))
    houses.append(house)

print(house_robbery(index))



