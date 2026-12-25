#Program that take a number and reverse it--12345
def ReverseNumber(No):
    ReverseNumber = 0
    while No > 0:
        LastDigit = No % 10
        ReverseNumber = ReverseNumber * 10 + LastDigit
        No = No // 10
    return ReverseNumber


def main():
    Value = int(input("Enter the number : "))
    Result = ReverseNumber(Value)
    print(Result)
    pass
if __name__ == "__main__":
    main()

