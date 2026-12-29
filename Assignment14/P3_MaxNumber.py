#Program which accepts 2 numbers and return max number
Max = lambda No1,No2 : No1 if No1 > No2 else No2

def main():
    No1= int(input("Enter the first number : "))
    No2= int(input("Enter the second number : "))

    Result = Max(No1,No2)
    print(Result)


if __name__ == "__main__":
    main()