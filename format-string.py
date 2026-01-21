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
#to keys inside placeholders positional args are passed instaed of keyword args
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

#0 in placeholder means not a string literal
#saying use value at position 0 in format
string8 = "{0}{c}".format('hello', c='world')
print(string8)
