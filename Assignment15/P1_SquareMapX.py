##lambda function using map  which accepts list of numbers and returns list of squares of each number

def mapX(Task,Data):#list [1,2,3]
    mapList = list()
    for i in Data:
        Result = Task(i)
        mapList.append(Result)
    return mapList

#lambda function
Square = lambda x: x*x

def main():
    Data = [] 
    print("Enter the number of elements ")
    Size = int(input())

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)
#Func call
    Result = list(mapX(Square,Data))
    print(Result)



if __name__ == "__main__":
    main()