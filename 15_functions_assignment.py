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
    hundred_digit = nums // 100
    remaining_digit = nums % 100
    result = one_word[hundred_digit] + " Hundred "

    if remaining_digit > 0:
        result += " " + two_digit_words(remaining_digit)

    return result

def four_digit_words(nums):
    thousand_digit = nums//1000
    remaining_digit = nums%1000
    result = one_word[thousand_digit] + " thousand "
    if remaining_digit > 0:
        result += " " + three_digit_words(remaining_digit)

    return result

def five_digit_words(nums):
    ten_thousand_digits = nums//1000
    remaining_digit = nums % 1000
    result = two_word[ten_thousand_digits] + " thousand " 
    if remaining_digit > 0:
        result += " " + four_digit_words(remaining_digit)

    return result

def six_digit_words(nums):
    lakh_digits = nums//100000
    remaining_digit = nums % 100000
    result = one_word[lakh_digits] + " lakh " 
    if remaining_digit > 0:
        if remaining_digit < 1000:
            result += " " + three_digit_words(remaining_digit)
        elif remaining_digit < 10000:
            result += " " + four_digit_words(remaining_digit)
        else:
            result += " " + five_digit_words(remaining_digit)
    return result

nums = int(input("Enter two digit number: "))

if len(str(nums)) == 2:
    print(two_digit_words(nums))
elif len(str(nums)) == 3:
    print(three_digit_words(nums))
elif len(str(nums)) == 4:
    print(four_digit_words(nums))
elif len(str(nums)) == 5:
    print(five_digit_words(nums))
elif len(str(nums)) == 6:
    print(six_digit_words(nums))