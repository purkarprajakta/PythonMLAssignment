#Program to calculate factorial of a number
def Factorial(No):
    Result = 1
    for i in range(2,No+1):
        Result = Result * i
    return Result


def main():
    Value = int(input("Enter the number : "))
    Answer = Factorial(Value)
    print(Answer)

if __name__ == "__main__":
    main()
