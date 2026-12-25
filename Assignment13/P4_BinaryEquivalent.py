#Program which accept one number and print its binary equivalent
def Binary(No):
    binary = ""
    while No > 0:
        remainder = No % 2
        binary = str(remainder) + binary
        No = No // 2

    return binary  
    print(binary)


def main():
    Value = int(input("Enter the number "))
    Result = Binary(Value)
    print(Result)

if __name__ == "__main__":
    main()