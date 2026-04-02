#1.basic use case
#python cuts the string just before the seperator
#collects characters to form a string
#appends to list
# str = "apple#banana#kiwi#orange"
# print(str.split("#",2))

#2.Edge cases
#if no splitting happens because its an empty string
#then python returns the original string as a list
str1 = ""
# print((str1.split("#",2)))

#python performs min(maxsplit,numberOfseperators)
#so 1,2,3 gives different outputs but 3 and so on gives same output
str2 = "apple#banana#kiwi#orange"
# print((str2.split("#",4)))

#negative maxsplit is no limit according to python
str3 = "apple#banana#kiwi#orange"
# print(str3.split("#",-1))

#python treats the entire seperator as string
#one seperator before 'a' and quotes and collects empty string and appends to list
#another seperator after 'e' before end quotes and returns the empty string to list
str4 = "apple#banana#kiwi#orange"
# print((str4.split("apple#banana#kiwi#orange")))

#3.split() with Exception handling

def splitting(text,delimiter,splits):
    if not isinstance(text,str):
       raise AttributeError(f"{text} is not string")
    if not isinstance(splits,int):
       raise TypeError(f"{splits} should be integer")
    if len(text) == 0:
       return "text is empty string cant split"
    print(text.split(delimiter,splits))
splitting("apple#banana#kiwi#orange","#",3)
splitting(12345,"#",3)
splitting("","#",3)

#4.mini project
#from this server log extract date,level,event and reference
log = "2026-01-20|ERROR|PaymentFailed|order456"
log_extracts = log.split("|",3)
# print(log_extracts)

#alternate method sequence unpacking
date,level,event,ref = log.split("|",3)
# print("Date:",date)
# print("level:",level)
# print("event:",event)
# print("ref:",ref)
