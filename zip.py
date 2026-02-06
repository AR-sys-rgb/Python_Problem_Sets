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
# print(person_votable)

#4.edge case,empty iterable returns empty
for l1,l2 in zip([],[1,2]):
    print(l1,l2)

#5.edge case
for n1 in zip([2,3,4]):
    print(n1)

