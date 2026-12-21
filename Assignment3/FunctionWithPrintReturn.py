def Addition(No1,No2):
    Ans = No1+No2
    return Ans

def main():
    No1=int(input("Enter 1st number"))
    No2=int(input("Enter 2nd Number"))

    Result= Addition(No1,No2);
    print("Addition is :", Result)

                
if __name__ == "__main__":
    main()