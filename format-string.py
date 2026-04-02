#1.basic use case
string = "{s}{c}{j}".format(j='Jaipur',s='swathi',c='computers')
print(string)

#2.edge cases
string2 = "{s}{c}{j}".format(j=1,s='',c='computers')
print(string2)

# key j exists in placeholder
# but j is missing in format
# so key error
string3 = "{s}{c}{j}".format(s='swati',c='computers')
print(string3)

# placeholders hold keys.
#to keys inside placeholders positional args are passed instead of keyword args
#so key error
string4 = "{s}{c}{j}".format('swati','computers','Jaipur')
print(string4)

#key j in not in placeholder, so doesnt print
string5 = "{s}{c}".format(j='Jaipur',s='swathi',c='computers')
print(string5)

string6 = "{s}{c}{j}".format(j='',s='swathi',c='computers')
print(string6)

string7 = "{s}{c}{j}".format(j=None,s='swathi',c='computers')
print(string7)

string8 = "{s}{c}{j}".format(j=' ',s='swathi',c='computers')
print(string8)


#0 in placeholder means not a string literal
#saying use value at position 0 in format
string10 = "{0}{c}".format('hello', c='world')
print(string10)

# 3.Exception Handling
def formattingString(name,age,height,address):
    try:
        return "{n} {a} {h} {add}".format(n= name, a = age, h = height)
    except KeyError as e:
        return f"Error: {e}"
# print(formattingString("Abc", 21,5.9,"hsr Layout"))

#4.Mini project1 item ownership formatter
def formatString(itemOwner, item, place):
    try:
        return "{u} | {i} | {p}".format(u = itemOwner, p = place, i = item)
    except KeyError as e:
        return f"Missing placeholder key: {e}"
print(formatString("swati", "computers", "Bangalore"))

#4.Mini project2 item ownership formatter(alternate)
def formstring(userData):
    try:
        return "{n}{co}{ci}".format(n = userData["name"],co = userData['course'],ci = userData['city'])
    except KeyError as e:
        return f"Missing key name {e}"

user1 = {
    "name": "swathi",
    "course": "computers",
    "city": "Jaipur"
}
user2 = {
    "name": "swathi",
    "course": "computers"
}
print(formstring(user1))
print(formstring(user2))