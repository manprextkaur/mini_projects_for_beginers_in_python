from functools import reduce
expense=[6000,3050,9000,5000,10000]
total=reduce(lambda a,b:a+b,expense)
print("expense:",expense)
print("Total:",total)
average=total/len(expense)
print("avergae:",average)
