#write a lambda function which accept list of string and returns list of string having length greater than 5
def FilterX(StrLength,Data):
    FData = []
  
    for i in Data:
        if StrLength(i) == True:
            FData.append(i)
    return FData
    
StrLength = lambda x: len(x) > 5
print(StrLength)

def main():
    #accept list of string
    Data = []
    Size = int(input("Enter the number of elements in list of string "))
    for i in range(Size):
        InputString = input("Enter the string : ")
        Data.append(InputString)
    print(Data)
    ResultList =  list(FilterX(StrLength,Data))
    print(ResultList)

if __name__ == "__main__":
    main()