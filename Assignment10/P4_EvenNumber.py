#Program which accept number and print all even numbers till that number
def EvenNumber(No):
    EvenNo = []
    for i in range(1,No+1):
        if i % 2 == 0:
          #  print(i, end = " ")
         EvenNo.append(i)
    return EvenNo

def main():
    Value = int(input("Enter the number : "))
    Result = EvenNumber(Value)
    print(Result)

if __name__ == "__main__":
    main()