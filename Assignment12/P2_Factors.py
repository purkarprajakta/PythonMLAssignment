#Program which accept one number and print its factors
def Factors(No):
    Listfact = []
    for i in range (1,No+1):
        if No % i == 0:
           # print(i)
            Listfact.append(i)
    return Listfact


def main():
    Value = int(input("Enter the number : "))
    Result = Factors(Value)
    print(Result)
if __name__ == "__main__":
    main()    