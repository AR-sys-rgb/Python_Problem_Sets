#1.basic use case
quantity = 100
price = 100.23
#promotes integer to float to avoid losing decimal precision, first 100 becomes 100.00 then addition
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
print(hex(34))
print(oct(34))
#clas int,float,string,sequence have its string representation of the object, and returns it.
#convert any value to string, because every object has its own string representation
print(str(111))
print(str(11.2))
print(str('c'))
print(str([1,2,3]))

#convert string to int
#so point is int class checks if the characters inside quotes are valid numbers,
# if numbers means whole number, negative or positive, then returns a new int object
#string should be numeric format only, whole numbers(+ or -),leading zeros ignored,no decimals
print(int("100"))
print(int("001"))
print(int("-25"))
print(int(True))

#so float takes input, checks the characters inside the quotes,
#if whole number, float,True or False(without quotes) then creates a new float object and returns it.
#anything else returns value error?
#string to float, accepts numeric value only and other value will fail
print(float("100.25"))
print(float("100"))
print(float("-250"))
print(float("  2.13  "))

#2.edge cases
print(int("25.25"))
print(int("names"))
print(float("ghj"))
print(int("True"))