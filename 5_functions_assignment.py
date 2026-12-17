def is_anagram(name1, name2):
    if len(name1) != len(name2):
        return False

    freq = {}
    for char in name1:
        freq[char] = freq.get(char, 0) + 1

    for char in name2:
        if char not in freq or freq[char] == 0:
            return False
        freq[char] -= 1

    return True
		


name1 = input("Enter first name: ")
name2 = input("Enter second name: ")

print(is_anagram(name1,name2))