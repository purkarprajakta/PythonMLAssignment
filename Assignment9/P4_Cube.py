#Write a program that accepts one number and print square of that number

def Cube(No):
    Ans = No * No * No
    return Ans

def main():
    
    Value = int(input("Enter the number : "))
    Result = Cube(Value)
    print(Result)
    
if __name__ == "__main__":
    main()