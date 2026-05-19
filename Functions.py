# Basic syntax
def getname():
    print("basic function syntax")

getname() #Calling the above function

def get_name_dynamic(name):
    print("My Name -->" ,name)

get_name_dynamic("Jinson")# passing argument value to the above function


def get_addition(a,b):
    return a+b

print(get_addition(3,4))
print("Addition of provided two numbers --> ",get_addition(int(input("Value of a: ")),int(input("Value of b: "))))