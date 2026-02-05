#1basic use case
#one ordered list instead of many, original lists is unchanged,order is maintained
morning_tasks = ["exercise","study"]
evening_tasks = ["work", "relax"]

day_tasks = morning_tasks + evening_tasks
# print(f"day_tasks = {day_tasks}")

#1edge case
hsr_layout = []
btm_layout = ["23rd", "30th"]
jayanagar = [None]
combined_address = hsr_layout + btm_layout + jayanagar
# print(f"combined_address = {combined_address}")

#2edge case
tasks = [["morning","evening"]]
events = []
daily_events = tasks + events
# print(f"daily_event = {daily_events}")

#3.edge case
morning = [None]
noon = [""]
evening = [" "]
event = morning +noon+ evening
# print(f"event = {event}")

#4.edge case
numbers = [100,23.56,78.90]
letters = ['a','g','c']
# digits = numbers + 2 + letters
# print(f"digits = {digits}")

#exception handling
def office(t1,t2,times):
    try:
        teams = t1 + t2 + times
        return f"teams = {teams}"
    except TypeError as e:
        return f"Error : {e}"
# print(office([],[],2))
# print(office(["spirent"],["eflight"],[]))
# print(office([""," "],[" ", "  "], None))

#mini-project
#if i use studentsList,or other variable outside try block i will get undefined
def studentsData(classA,classB,classC):
    #if not list
    if not isinstance(classA,list):
        raise TypeError("classA is not a list")
    if not isinstance(classB,list):
        raise TypeError("classB is not a list")
    if not isinstance(classC,list):
        raise TypeError("classC is not a list")
    #combined all classes and resulting list is coverted to set to remove duplicates and revert to list
    studentsList = list(set(classA + classB + classC))
    studentsList.sort()
    print(f"Final Students list:")
    for student in studentsList:
        print(student)
    print(f"\nTotal number of students is: {len(studentsList)}")
    if (len(classA) or len(classB) or len(classC) == 0):
        print(f"length of classA:{len(classA)},length of classB:{len(classB)},length of classC:{len(classC)}")

# studentsData(["Alice", "Bob", "Charlie"],["David", "Eve", "Alice"],["Frank", "Bob", "Grace"])
# studentsData(["Alice", "Bob", "Charlie"],2,["Frank", "Bob", "Grace"])
# studentsData(["Alice", "Bob", "Charlie"],["David", "Eve", "Alice"],[["Frank", "Bob", "Grace"]])
studentsData(["Alice", "Bob", "Charlie"],["David", "Eve", "Alice"][[]])