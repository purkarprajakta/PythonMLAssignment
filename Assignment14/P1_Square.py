#Lambda function to accept one number and returns square of that number

Square = lambda i : (i * i )

def main():
    No = int(input("Enter the number : "))
    Ans = Square(No)
    print(Ans)

if __name__ == "__main__":
    main()