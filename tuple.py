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
