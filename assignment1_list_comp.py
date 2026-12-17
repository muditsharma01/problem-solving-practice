years = [2022,2025,2023,2026,2021]

c_year = int(input("Enter current year: "))

print("Years in list are: ", years)

less_expire = [x for x in years if x > c_year]
print(less_expire)
