#basic case
details = ('swathi', 109,1)
print(details)
print(details[0])
print(details[1:3])
print(details[2:])
print(details * 2)
print(details + details)
print("---------------------------")
ip_address = ("100.90","23.67","67.98","54.87")
#edge case
#-0 behaves like 0
print(ip_address[-0])
#default stepper is +1,but slicing is from right to left,python doesnt move backward so prints empty tuple
print(ip_address[-1:-3])
#negative repetitor n<=0, means negative repetitor means returns empty and doesnt raise error
print(ip_address * -2)

#exception handling
def tuple_testing(fruits,start,stop,stepper,repetitor,veggies):
    if not isinstance(fruits,tuple):
        raise TypeError(f"{fruits} should be tuple")
    if len(fruits) == 0:
        raise ValueError(f"{fruits} is empty")
    if not isinstance(veggies, tuple):
        raise TypeError(f"{veggies} should be tuple")
    if len(veggies) == 0:
        raise ValueError(f"{veggies} is empty")

    for number in (start,stop,stepper):
        if not isinstance(number,int):
            raise TypeError(f"{number} should be integer")
    if not isinstance(repetitor,int):
        raise TypeError("repetitor should be int")
    if repetitor < 0:
        raise ValueError(f"{repetitor} cannot be negative")
    sliced_fruits = fruits[start:stop:stepper]
    print(f"Sliced tuple is: {sliced_fruits}")
    print(f"Repeated sequence is {sliced_fruits * repetitor}")
    print(f"Concatenated result = {sliced_fruits + veggies}")

# tuple_testing(fruits=("apple", "banana", "cherry", "date"),start=1,stop=4,stepper=1,repetitor=2,veggies=("carrot","beans"))
tuple_testing(fruits=("apple", "banana", "cherry", "date"),start=1,stop=3,stepper=1,repetitor=-3,veggies=["carrot","beans"])