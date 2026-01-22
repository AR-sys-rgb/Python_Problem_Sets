#1.basic use case
#elements of the sequence get repeated n number of times
names =[109, 'swati']
print(names * 2)

#2.edge cases
#n <=0 means repeat elements 0 times
names1 = [110,'swati']
print(names1 * 0)
print(names * -1)
#cant multiply sequence by non-int of type float
print(names * 2.0)


