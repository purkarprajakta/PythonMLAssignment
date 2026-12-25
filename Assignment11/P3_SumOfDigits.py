#Program which accepts one number and prints Sum of digit in that number 

def SumOfDigit(No):
    Sum = 0
    while No > 0:
        Digit = No % 10 
        Sum = Sum + Digit
        No = No // 10
    return Sum

def main():
    Value = int(input("Enter the number : "))
    Result = SumOfDigit(Value)
    print(Result)


if __name__ == "__main__":
    main()
