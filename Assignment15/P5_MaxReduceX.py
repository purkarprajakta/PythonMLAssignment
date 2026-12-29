#Lambda function using reduce which accepts list of nos and return maximum elemsnt
from functools import reduce
def reduceX(Max,Data):
    MaxElement = Data[0]
    for i in Data:
       MaxElement =  Max(MaxElement,i)
    return MaxElement



Max = lambda a,b: a if a > b else b

def main():
    #accept list of nos
    Data = list()
    Size = int(input("Enter the no of elements: "))

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)

    # add fun call
    Result = reduceX(Max,Data)
    print(Result)

if __name__ == "__main__":
    main() 