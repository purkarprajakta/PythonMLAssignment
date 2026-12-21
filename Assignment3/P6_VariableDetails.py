#Program to display Datatype,memory address,size in bytes of a variable entered by user

from sys import getsizeof
from ast import literal_eval
variable = literal_eval(input("Enter variable: "))#interprete the input as literal
print("Datatype is :", type(variable))
print("Memory address is : ",id(variable))
print("Size is", getsizeof(variable))

