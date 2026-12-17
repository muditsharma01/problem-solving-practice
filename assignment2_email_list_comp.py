name = ["Arun Jhanwar", "Babu Sharma", "Chameli Boola"]

email_list = [''.join(x.split()).lower() + "@google.com" for x in name]

print(name)
print(email_list)