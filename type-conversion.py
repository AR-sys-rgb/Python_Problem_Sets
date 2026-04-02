#1.basic use case
quantity = 100
price = 100.23
#promotes integer to float to avoid losing decimal precision, first 100 becomes 100.00 then addition
total = quantity + price
# print(total)

quantityFruits = 100
priceFruits = 100.24
#float converted to int, int truncates decimal number not round
totalPrice = quantityFruits + int(priceFruits)

letter = 'c'
#converts character to integer
print(ord(letter))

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
#if numbers means whole number, negative or positive, then returns a new int object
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
#python internally performs strip() to remove spaces
print(float("  2.13  "))

#2.edge cases
# print(int("25.25"))
# print(int("names"))
# print(float("ghj"))
# print(int("True"))
# print(float("12,78"))

#Exception handling cases,converting string to int
inputs = ["123", "45.6", "abc", "-25"]
for item in inputs:
    try:
        value = int(item)
        # print(f"Converted '{item}' to integer: {value}")
    except ValueError as e:
        print(f"Cannot convert '{item}' to 'integer'")
#convert string to float
inputs1 = ["100", "3.14", "1e3", "abc", "nan", "-333.333"]
for element in inputs1:
    try:
        stringToFloat = float(element)
        #1e3 is treated as 1000.0 because numbers written with e are treated as floating point numbers
        print(f"Converted '{element}' to float: {stringToFloat}")
    except ValueError:
        print(f"Cannot convert '{element}' to float")
#multiple exceptions
value = "abc"
#outer try is converting string to int, but value is not numeric,
#execution jumps to outer except block, the inner try block is never executed
#Because the error occurs before Python reaches this line, the program skips it completely.
try:
    n1 = int(value)
    try:
        n2 = float(value)
    except ValueError:
        print(f"cannot convert {value} to float")
except ValueError:
    print(f"cannot convert {value} to int")

#Mini-project
def itemPrices(price):
    for items in price:
        try:
            itemPrice = float(items)
            print(f"added price: {itemPrice}")
        except ValueError as e:
            print(f"Invalid input: {e}.Please enter a valid number")

price_list = input("enter 5 item prices : ").split()
itemPrices(price_list)