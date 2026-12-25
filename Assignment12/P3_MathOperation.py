#Program to which accepts addition,subtraction,multiplication,division
def Addition(No1, No2):
    Result1 = No1 + No2
    return Result1

def Subtraction(No1, No2):
    Result2 = No1 - No2
    return Result2

def Multiplication(No1, No2):
    Result3 = No1 * No2
    return Result3

def Division(No1, No2):
    Result4 = No1 / No2
    return Result4

def main():
    Value1= int(input("Enter 1st Number : "))
    Value2= int(input("Enter 2nd Number : "))

    Add = Addition(Value1,Value2)
    print("Addition of 2 numbers is ",Add)

    Sub = Subtraction(Value1,Value2)
    print("Subtracion of 2 numbers is ",Sub)

    Mult = Multiplication(Value1,Value2)
    print("Multiplication of 2 numbers is ",Mult)

    Div = Division(Value1,Value2)
    print("Division of 2 numbers is ",Div)
    

if __name__ == "__main__":
    main()
