#Write a number which accept one number and check if it is perfect or not
#Perfect no sum of its factors = that number

def IsPerfect(No):
    Sum = 0
    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i
    if (No == Sum):
        return True
            

def main():
    Value = int(input("Enter number : "))
    Result = IsPerfect(Value)
    if Result == True:
        print("Perfect Number")


if __name__ == "__main__":
    main()