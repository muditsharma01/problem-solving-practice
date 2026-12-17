'''

1
23
456
7123
45671
234567
1234567

'''
n = int(input("Enter the number: "))
i = 1
k= 1

while i<=n:
    j=1
    while j <=i:
        print(k, end=" ")
        k+=1
        if k> n:
            k=1
        j+=1
    print()
    i+=1