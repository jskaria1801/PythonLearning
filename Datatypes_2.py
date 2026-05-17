a = 10
b = 10.5
c = "Hello World"
d  = "pytest"
e = 10 +3j

print("Datatypes for a is ", type(a))
print("Datatypes for b is ", type(b))
print("Datatypes for c is ", type(c))
print("Datatypes for d is ", type(d))
print("Datatypes for e is ", type(e))

#List

list_object = [1,2.7,3,4.2,5]
print("List Object is", list_object)
print(list_object[2])
print(type(list_object))

list_object[2] = "String updated"
print(list_object[2])

#Tuple
#-------------------

tuple_object = (1,2.5,"world")
print("Tuple Object is", tuple_object)
print(type(tuple_object))

# tuple_object[2]= "hi"
# print(tuple_object[2])
#assignment is not allowed for Tuple

#Dictionary

dict_obj = {"Name" : "Jinson" ,2 : "Test" , 3: 50}
print("Dictionary Object", dict_obj)
print(dict_obj['Name'],dict_obj[3])