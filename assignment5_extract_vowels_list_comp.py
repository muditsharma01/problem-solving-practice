words = ["apple", "banana", "grape", "orange"]
vowels = "aeiou"

list1 = [(word,len([x for x in word if x in vowels])) for word in words]

print(list1)