



def check_password(password):

    if len(password) < 4:
        return "Weak"
    if len(password) < 8:
    	return "Medium"

    upper = lower = digit = special = False

    for char in password:
        if char.isupper():
            upper = True
        elif char.islower():
            lower = True
        elif char.isdigit():
            digit = True
        else:
            special = True

    if upper and lower  and digit and special :
      	return "Strong"
    else:
    	return "Weak"




password = input("Enter the password to check: ")

print(check_password(password))