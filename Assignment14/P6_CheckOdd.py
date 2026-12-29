#Program which accpet 1 number and returns true if no is odd
is_Odd = lambda No : True if No % 2 != 0 else False

def main():
    No = int(input("Enter the number : "))
    Result = is_Odd(No)
    print(Result)

if __name__ == "__main__":
    main()
