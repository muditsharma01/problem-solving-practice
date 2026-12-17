
def first_non_repeating(text):

	freq = {}

	for x in range(len(text)):
		freq[text[x]] = freq.get(text[x],0)+1

	for x in text:
		if freq[x] == 1:
			print(x, " : ", freq[x])
			break
	

text = input("enter the text: ")

first_non_repeating(text)