#Lambda function using reduce which accepts list of nos and return minimum element
from functools import reduce
def reduceX(Min,Data):
    MinElement = Data[0]
    for i in Data:
       MinElement =  Min(MinElement,i)
    return MinElement

Min = lambda a,b: a if a < b else b

def main():
    #accept list of nos
    Data = list()
    Size = int(input("Enter the no of elements: "))

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)

    # add fun call
    Result = reduceX(Min,Data)
    print(Result)

if __name__ == "__main__":
    main() 