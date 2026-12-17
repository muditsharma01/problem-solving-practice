def digital_root_cal(num):

    while num >= 10:
        sum = 0

        while num > 0:
            digit = num % 10
            sum += digit
            num = num // 10

        num = sum
    return num


num = int(input("Enter a number: "))
print("Digital Root:", digital_root_cal(num))