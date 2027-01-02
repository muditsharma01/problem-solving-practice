houses = []

def house_robbery(start,end):

    if start == end:
        return house[start]

    if start>end:
        return 0

    pick = house[start] + house_robbery(start+2,end)
    not_pick = house_robbery(start+1,end)

    return max(pick,not_pick)


n = int(input("Enter the number of houses: "))

for i in range(n):
    house = int(input("Enter the house value: "))
    houses.append(house)

if n == 1:
    print(houses[0])
else:
    case1 = house_robbery(0,n-2)
    case2= house_robbery(1,n-1)
    print(max(case1,case2))







n = int(input("Enter a number: "))
for i in range(n):
    house = int(input("Enter house value: "))
    houses.append(house)

if n==1:
    print(houses[0])
else:
    case1 = house_robbery(0,n-2)
    case2 = house_robbery(1,n-2)

    print(max(case1,case2))