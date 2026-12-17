


def is_palindrome(sentence):
	sentence = sentence.lower()

	text = ""

	for char in sentence:
		if char.isalnum():
			text+=char

	if text == text[::-1]:
		return True
	else:
		return False



sentence = input("Enter the sentence: ")

print(is_palindrome(sentence))