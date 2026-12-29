#Program which accpet 1 number and returns true if no is even
is_Even = lambda No : True if No % 2 == 0 else False

def main():
    No = int(input("Enter the number : "))
    Result = is_Even(No)
    print(Result)

if __name__ == "__main__":
    main()
