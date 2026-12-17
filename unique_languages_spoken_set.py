person1 = {'Hindi','English'}
person2 = {"Gujarati", "Hindi"}
person3 = {"Tamil", "English"}

#task to print unique languages

first = person1.union(person2)
final_set = person3.union(first)
print(f"Unique languages spoken: {final_set}")