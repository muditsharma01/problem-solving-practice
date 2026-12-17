text = input("Enter the paragraph or text: ")

text = text.lower()

punctu = ['.',',','/','?','-','!',';',':']

for x in punctu:
	text = text.replace(x,"")

words = text.split()

freq = {}

for x in words:
	if x in freq:
		freq[x]+=1
	else:
		freq[x] = 1


#task 1 : most frequently occuring word

max_count = 0
name = ""
for word, count in freq.items():
	if count > max_count:
		max_count = count
		name = word

print("Word: ", name)
print("No. of times: ", max_count)


#task - 2 number of unique words

unique = 0

for word, count in freq.items():
	if count == 1:
		unique+=1

print(unique)