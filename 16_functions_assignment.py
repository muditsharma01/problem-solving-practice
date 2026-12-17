'''
converting indian currency in words without recursion

'''


one_word = ["zero","one","two","three","four","ive","six","seven","eight","nine","ren","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]

two_word = ["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]

def two_digit_words(nums):

    if nums < 20:
        return one_word[nums]

    elif nums < 100:
        ten_digit = nums // 10
        one_digit = nums % 10
        result = two_word[ten_digit] + " " + one_word[one_digit]
        return result

def three_digit_words(nums):
	hundred_digit = nums//100
	remaining_digit = nums % 100
	result = one_word[hundred_digit] + " hundred"

	if remaining_digit > 0:
		if remaining_digit <20:
			result+= " " + one_word[hundred_digit]
		else:
			ten_digit = remaining_digit//10
			one_digit = remaining_digit % 10

			result+= " " + two_word[ten_digit]

			if one_digit > 0:
				result+= " " + one_word[one_digit]
	return result

def four_digit_words(nums):
	thousand_digit = nums // 1000
	remaining_digit = nums % 1000
	result = one_word[thousand_digit] + " thousand"

	if remaining_digit>0:
		hundred_digit =  remaining_digit // 100
		last_digits = remaining_digit % 100

		if hundred_digit>0:
			result += " "+one_word[hundred_digit] + " hundred"

		if last_digits > 0:
			if last_digits < 20:
				result += " "+ one_word[last_digits]
			else:
				ten_digit = last_digits // 10
				one_digit = last_digits % 10

				result += " " + two_word[ten_digit]

				if one_digit > 0:
					result+= " "+one_word[one_digit]

	return result


nums = int(input("Enter a number: "))

if nums<0:
    print("Please enter a positive number")
elif nums< 10:
    print(one_word[nums])
elif nums<100:
    print(two_digit_words(nums))
elif nums<1000:
    print(three_digit_words(nums))
elif nums<10000:
    print(four_digit_words(nums))
else:
    print("Number out of supported range")