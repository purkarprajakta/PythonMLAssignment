#Program which accept number and print all even numbers till that number
def OddNumber(No):
    OddNo = []
    for i in range(1,No+1):
        if i % 2 != 0:
         #print(i, end = " ")
         OddNo.append(i)
    return OddNo

def main():
    Value = int(input("Enter the number : "))
    Result = OddNumber(Value)
    print(Result)
    
if __name__ == "__main__":
    main()