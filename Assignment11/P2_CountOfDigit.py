#Program which accepts one number and prints count of digit in that number 

def CountOfDigit(No):
    Count = 0

    if No == 0:
        Count = 1
    else:
        while No > 0:
            Digit = No % 10 #seperete digit from number
            Count = Count + 1
            No = No // 10 #Removes last digit which is already counted.used // floor division operaotr as it given rounded division

    return Count


def main():
    Value = int(input("Enter the number : "))
    Result = CountOfDigit(Value)
    print(Result)


if __name__ == "__main__":
    main()
