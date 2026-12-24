#Write a program that accepts one number and print square of that number

def Square(No):
    Ans = No * No
    return Ans

def main():
    
    Value = int(input("Enter the number : "))
    Result = Square(Value)
    print(Result)
    
if __name__ == "__main__":
    main()