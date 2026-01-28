#data processor accepts input from user and outputs it only after input validation
#isdigit,isaplha are attributes of string only and checks each character and returns true if yes.
def dataprocessor(name,age,email):
    data = []
    if not name.isalpha():
        raise ValueError("please enter valid name")
    data.append(name)
    if age.isdigit():
        age1 = int(age)
        data.append(age1)
    else:
        raise ValueError("age must be a whole number")
    if not isinstance(email,str):
        raise ValueError("email is not valid")

    data.append(email)
    print(f"{name} is {age} years old. email is {email}")

n,a,e = input("enter the 3 inputs from user: ").split(",")
dataprocessor(n,a,e)

#improvised method to include initials or space in name
def dataprocessor1(name,age,email):
    data = []
    if all(char.isalpha() or char == " " or char == "." for char in name):
        data.append(name)
    else:
        raise ValueError("please enter valid name")
    if age.isdigit():
        age1 = int(age)
        data.append(age1)
    else:
        raise ValueError("age must be a whole number")
    if not isinstance(email,str):
        raise ValueError("email is not valid")

    data.append(email)
    print(f"{name} is {age} years old. email is {email}")

n,a,e = input("enter the 3 inputs from user: ").split(",")
dataprocessor1(n,a,e)