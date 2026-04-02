from collections.abc import Sequence
#1.basic use case
names = ["swathi", "swetha"]
degree = ["B.E","Mtech"]
age = [25,30]
names_age = tuple(zip(names,age,degree))
# print(f"Person info: {names_age}")

#2.edge case,stops at the shortest iterable,extras are ignored
os = ["mac","linux"]
systems = [1,2,3]
systems_os = tuple(zip(systems,os))
# print(systems_os)

#3.edge case,string is iterable,each character is taken by zip
person_names = ["swathi",""," "]
votable_age = [18,23,None]
text = "456fgfgf"
person_votable = tuple(zip(person_names,votable_age,text))
print(person_votable)

#4.edge case,empty iterable returns empty
for l1,l2 in zip([],[1,2]):
    print(l1,l2)

#5.edge case
#when you want to process each item seperately
for n1 in zip([2,3,4]):
    print(n1)

#7.miniproject
def zipFunction(names,age,address):
    if not isinstance(names,Sequence):
        raise TypeError("names is not sequence")
    for name in names:
        if not all(ch.isalpha() or ch == " " or ch == "." for ch in name):
            raise TypeError(f"Invalid name: {name}")

    if not isinstance(age,Sequence):
        raise TypeError("age is not sequence")
    for num in age:
        if not all(ch.isdigit() for ch in num):
            raise TypeError(f"Invalid age: {age}")

    if not isinstance(address, Sequence):
        raise TypeError("address is not sequence")
    else:
        for addr in address:
            if not isinstance(addr,str):
                raise TypeError(f"Invalid address: {addr}")
    #when you want the combined result
    result = list(zip(names,age,address))
    print(result)
person_names = input("Enter 3 names: ").split(",")
person_age = input("Enter 3 numbers: ").split(",")
person_address = input("Enter 3 pincodes: ").split(",")
zipFunction(names = person_names,age = person_age,address = person_address)


        

