#Lambda function using reduce which accepts list of nos and return addition of all elemsnts
from functools import reduce
def reduceX(Addition,Data):
    Sum = 0
    for i in Data:
       Sum = Addition(Sum,i)
    return Sum

Addition = lambda a,b: a+b

def main():
    #accept list of nos
    Data = list()
    Size = int(input("Enter the no of elements: "))

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)

    # add fun call
    Result = reduceX(Addition,Data)
    print(Result)





if __name__ == "__main__":
    main() 