#lambda function using filter which accepts list of numbers and return list of even nos
def FilterX(EvenNo, Data):
   FData = []
   for i in Data:
     if EvenNo(i) == True:
        FData.append(i)
   return FData
   
            
EvenNo = lambda x: x%2 == 0

def main():
    #accept lsit from user
    Data = []
    Size = int(input("enter the number of elements : "))

    for i in range(Size):
      inputNo =  int(input())
      Data.append(inputNo)
    print(Data)

# userdefind filter
    Result =list(FilterX(EvenNo,Data))
    print(Result)



if __name__ == "__main__":
    main()