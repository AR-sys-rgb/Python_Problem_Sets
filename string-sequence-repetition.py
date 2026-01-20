#1.basic use case
#print string twice
str2 = "swati computers!"
print(str2*2)

#2.edge case
#print string 0 times
print(str2 * 0)

#if n less than 0 python treates as repeat 0 times and returns empty sequence
print(str2 * -2)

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

