def is_lucky_ticket(num):

    mid_val = len(num) // 2

    if len(num) % 2 != 0:
        return "Invalid Ticket"

    sum1 = 0
    sum2 = 0

    for i in range(mid_val):
        sum1 += int(num[i])

    for i in range(mid_val, len(num)):
        sum2 += int(num[i])

    if sum1 == sum2:
        return "Lucky Ticket!"
    else:
        return "Sorry Better luck next time"


num = input("Enter your lottery ticket number: ")
print(is_lucky_ticket(num))