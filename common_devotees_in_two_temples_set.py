temple_a_visitors = {"Amit", "Rohan" , "Meera", "Sita"}
temple_b_visitors = {"Sita", "Vikas", "Meera", "Kunal"}

print("Devotees of both temples are: ")
combine_devotees = temple_a_visitors.union(temple_b_visitors)
print(combine_devotees,"\n")

#task - 2 Display common devotees

print("Common Devotees in both temples are: ")
common_devotees = temple_a_visitors.intersection(temple_b_visitors)
print(common_devotees)