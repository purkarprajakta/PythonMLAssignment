#Program which accept one number and returns cube of that number
Cube = lambda  No: No ** 3
    

def main():
    No = int(input("Enter the number : "))
    Ans = Cube(No)
    print(Ans)

if __name__ == "__main__":
    main()