#Program which accept number and return true if divisible by 5
is_Divisible = lambda No : True if No % 5 == 0 else None

def main():
    No = int(input("Enter the number : "))
    Result = is_Divisible(No)
    print(Result)

if __name__ == "__main__":
    main()