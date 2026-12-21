#function that accept 2 numbers and return there multiplication
def Mult(Value1,Value2):   #function
    Result=0
    Result=Value1*Value2
    return Result

def main():
    Value1=int(input("Enter 1st number"))
    Value2=int(input("Enter second number"))

    Answer =Mult(Value1,Value2)
    print("Multiplication  is",Answer)


if __name__ == "__main__":
    main()
    print("End of application")

  

