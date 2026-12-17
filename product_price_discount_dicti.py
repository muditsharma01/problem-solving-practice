product_prices = {}

n = int(input("Enter number of products: "))

for i in range(n):
	name = input("Enter Product name: ")
	price = float(input("Enter price: "))

	product_prices[name] = price 

discount = int(input("Enter Discount Percentage: "))
for name,price in product_prices.items():
	updated_price = price * (discount/100)
	price =  price - updated_price
	product_prices[name] = price

for x,y in product_prices.items():
	print(x," : ", y)
