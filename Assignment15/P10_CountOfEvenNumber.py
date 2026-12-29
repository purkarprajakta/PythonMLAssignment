#lambda function using filter which accept list of nos and count of even nos return count of even nos
from functools import reduce

def FilterX(Even,Data):
    DataList = []
    for i in Data:
        if Even(i) == True:
            DataList.append(i)
   
    return DataList
             
        
Even = lambda x : x % 2 == 0

print(Even)

def main():
    Size = int(input("Enter number of elements"))
    Data = []
    for i in range(Size):
        No = int(input())
        Data.append(No)
    Fdata = [] 
    FData = list(FilterX(Even,Data))

    print ("Count of Even Numbers are : ",len(FData))

  
if __name__ == "__main__":
    main()