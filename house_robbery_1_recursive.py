values = []

def house_robbery(index):
    if index == 0:
        return values[index]

    if index == 1:
        return max(values[0], values[1])


    pick = values[index] + house_robbery(index-2)
    not_pick = 0 + house_robbery(index-1)

    return max(pick,not_pick)
        

index = int(input("Enter the number of values in list: "))
for i in range(0,index):
    value = int(input("Enter the value: "))
    values.append(value)

print(house_robbery(index-1))