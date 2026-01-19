#1.basic use case
#python cuts the string just before the seperator
#collects characters to form a string
#appends to list
str = "apple#banana#kiwi#orange"
print(str.split("#",2))

#2.Edge case
#if no splitting happens because its an empty string
#then python returns the original string as a list

str1 = ""
print((str1.split("#",2)))

#python performs min(maxsplit,numberOfseperators)
#so 1,2,3 gives different outputs but 3 and so on gaves same output

str2 = "apple#banana#kiwi#orange"
print((str2.split("#",4)))

#negative maxsplit is no limit according to python
str3 = "apple#banana#kiwi#orange"
print(str3.split("#",-1))
#python treats the ntire sepertar as string
#one seperator before a and quotes and collects empty string and appends to list
#another seperator after e before end quotes and returns the empty string to list
str4 = "apple#banana#kiwi#orange"
print((str4.split("apple#banana#kiwi#orange")))

#3.split() with Exception handling

def splitting(text,delimiter,splits):
    try:
        return text.split(delimiter,splits)
    except AttributeError:
        #.__name__ retreives the string version of the class name 'int'
        return f"Error:object {type(text).__name__} has no attribute 'split'"
print(splitting("apple#banana#kiwi#orange","#",3))
print(splitting(12345,"#",3))
print(splitting("","#",3))
