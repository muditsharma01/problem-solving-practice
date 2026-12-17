'''

                 1
                234
               56789
              1234567
             891234567
            89123456789
           1234567891234


'''

i=1
n=1
while i<=7:
    j = 1
    while j<= 7-i:
    	print(" ",end=" ")
    	j+=1
    j = 1
    while j<= 2*i-1:
    	print(n,end=" ")
    	n+=1

    	if n>9:
    		n=1
    	j+=1
    print()
    i+=1
