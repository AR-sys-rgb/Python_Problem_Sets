#1.basic use case
#elements of the sequence get repeated n number of times
names =[109, 'swati']
print(names * 2)

#2.edge cases
#n <=0 means repeat elements 0 times
names1 = [110,'swati']
print(names1 * 0)
print(names1 * -1)
#cant multiply sequence by non-int of type float
print(names * 2.0)

#3.Exception handling
def listRepetition(li, repetitor):
    try:
        return li * repetitor
    except TypeError as e:
        return f"error: {e}"
print(listRepetition([101,'swati'],3))
print(listRepetition([101,'swati'],3.0))
print(listRepetition([""],0))
print(listRepetition([""],2))
print(listRepetition(["","",""],2))

#4.mini-project
def listRepetitionProject(fruits,count):
        if not isinstance(count, int):
            return []
        if count <= 0:
            return []
        else:
            return fruits * count
print(listRepetitionProject(['apple','banana'], 2))
print(listRepetitionProject(['kiwi','orange'],"2.3"))
print(listRepetitionProject(['papaya','plum'],-2))
print(listRepetitionProject(['papaya','plum'],-2))
print(listRepetitionProject(['papaya','plum'],True))
