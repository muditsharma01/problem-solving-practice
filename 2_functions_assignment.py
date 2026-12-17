

arrivals = [900,940,950,1100,1500,1800]
departures = [910,1200,1120,1130,1900,2000]




def min_platforms(arrivals,departures):
	
	arrivals.sort()
	departures.sort()

	i =0 
	j = 0 
	platforms = 0 
	max_platforms = 0
	while i< len(arrivals) and j < len(departures):

		if arrivals[i] <= departures [j]:
			platforms+=1
			i+=1
			max_platforms = max(max_platforms, platforms)

		else:

			platforms-=1
			j+=1
	return max_platforms

result = min_platforms(arrivals,departures)
print(result)











result = min_platforms(arrivals,departures)