#1.basic use case
#print string twice
str2 = "swati computers!"
# print(str2*2)

#2.edge case
#print string 0 times
# print(str2 * 0)

#if n less than 0 python treates as repeat 0 times and returns empty sequence
# print(str2 * -2)

#3.exception handling
def sequenceRepetition(str,repetitor):
    try:
        print(str * repetitor)
    except TypeError as e:
        return f"Error: {e}"

print(sequenceRepetition("swati computers!",2))
print(sequenceRepetition("swati computers!","2"))
print(sequenceRepetition("swati computers!",2.0))
print(sequenceRepetition(None,2))

#4.mini project
def bannerPrinting(text,symbol,repeat):
    if not isinstance(text, str):
        raise TypeError("text must be string")
    if not isinstance(symbol, str):
        raise TypeError("char must be string")
    if not isinstance(repeat,int):
        raise TypeError("repeat must be integer")
    print(symbol * repeat)
    print(text)
    print(symbol * repeat)

bannerPrinting("APPLICATION STARTED", "=", "20")
bannerPrinting("Welcome", "=", 20)