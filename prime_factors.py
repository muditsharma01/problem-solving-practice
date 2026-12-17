'''
Prime factor -> 30 = 2 * 3 * 5

'''


num = int(input("enter a number: "))

i=2
while num>1:
    if num % i == 0:
        print(i)
        num//=i
    else:
        i+=1

 
