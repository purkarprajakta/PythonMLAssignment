def IsPalindromNumber(No):
    ReverseNumber = 0
    Number = No
    while Number > 0:
        LastDigit = Number % 10
        ReverseNumber = ReverseNumber * 10 + LastDigit
        Number = Number // 10
    
    if No ==  ReverseNumber:
        return True

def main():
    Value = int(input("Enter the number : "))
    Result = IsPalindromNumber(Value)
    if Result == True:
        print("Number is Palindrome ")



if __name__ == "__main__":
    main()