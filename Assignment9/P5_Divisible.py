#Write a program that accept one number and display whether divisible by 3 and 5

def Divisible(No):
    return No % 3 == 0 and No % 5 == 0 

def main():
    Value = int(input("Enter the number : "))
    Result = Divisible(Value)
    if Result == True :
        print("Divisible by 3 and 5")
    

if __name__ == "__main__":
    main()





    