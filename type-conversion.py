#1.basic use case
quantity = 100
price = 100.23
#promotes integer to float to avoid losing decimal precision
total = quantity + price
print(total)

quantityFruits = 100
priceFruits = 100.24
#float converted to int, int truncates decimal number not round
totalPrice = quantityFruits + int(priceFruits)
print(totalPrice)

letter = 'c'
#converts character to integer
print(ord(letter))
#
# print(hex(34))
# print(oct(34))
#convert any value to string, because every object has string representation
print(str(111))
print(str(11.2))
print(str('c'))
print(str([1,2,3]))

#convert string to int
#string should be numeric format only, whole numbers(+ or -),leading zeros ignored,no decimals
print(int("100"))
print(int("001"))
print(int("-25"))
print(int(True))

#string to float, accepts numeric formt only and adds decimal precision
print(float("100.25"))
print(float("100"))
print(float("-250"))

#2.edge cases
print(int("25.25"))
print(int("names"))
print(float("ghj"))
print(int("True"))