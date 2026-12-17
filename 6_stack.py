prices = [100, 80, 60, 70, 60, 75, 85]


def stock_span(prices):

	stack = []
	result = []
	for x in range(len(prices)):
		current_price = prices[x]
		span = 1 
		while len(stack) !=0 and current_price >= stack[-1][0]:

			prev = stack.pop()
			span += prev[1]
		stack.append((current_price,span))
		result.append(span)

	return result


print(stock_span(prices))