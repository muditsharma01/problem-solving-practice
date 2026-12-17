fb_leads = ["john@example.com", "alice@example.com", "bob@example.com", "carol@example.com", "dave@example.com"]
google_leads = ["eve@example.com", "bob@example.com", "frank@example.com", "alice@example.com", "grace@example.com"]
unsub_list = ["carol@example.com", "eve@example.com"]

fb_leads_set = set((fb_leads))
google_leads_set = set((google_leads))

#unqiue leads, Task -1
unqiue_leads = fb_leads_set.union(google_leads_set)


print("Unque Emails are: ")
print(unqiue_leads,"\n")

#removing people from unsub list Task - 2
print("These people are removed from the unqiue_leads: ")
print(unsub_list,"\n")
unsub_list_set = set((unsub_list))

for x in unsub_list_set:
	unqiue_leads.remove(x)

print("\nHere is the updated list of leads")
print(unqiue_leads)

#task -3 count and print total number of unique leads

count = 0
for x in unqiue_leads:
	count+=1

print("Total Unqiue leads are: ", count)

#task -4 Print updated leads in alphabatical order

print(sorted(unqiue_leads))

