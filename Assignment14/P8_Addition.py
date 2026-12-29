#Program which accepts two number and returns there addition
Addition = lambda No1,No2 : No1+No2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    Result = Addition(No1,No2)
    print(Result)

if __name__ == "__main__":
    main()