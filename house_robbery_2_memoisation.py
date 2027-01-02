houses = []

def house_robbery(start,end,dp):

    if start > end:
        return 0

    if start == end:
        return houses[start]

    if dp[start] != -1:
        return dp[start]

    pick = houses[start] + house_robbery(start+2,end,dp)
    not_pick = house_robbery(start+1,end,dp)

    dp[start] = max(pick,not_pick)
    return dp[start]


n = int(input("Enter the number of houses: "))
for i in range(n):
    house = int(input("Enter the house value: "))
    houses.append(house)

dp1 = [-1] * n 
dp2 = [-1] * n 

if n == 1:
    print(houses[0])
else:
    case1 = house_robbery(0,n-2,dp1)
    case2 = house_robbery(1,n-1,dp2)
    print(max(case1,case2))
