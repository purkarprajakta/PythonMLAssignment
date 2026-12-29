#lambda function using map  which accepts list of numbers and returns list of squares of each number
SquareMap = lambda x: x *x

def main():
   
    #Accept list from user
    Data = []
    Size =  int(input("Enter the number element : "))

    print("Enter the elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)
    
    mData = list(map(SquareMap,Data))
    print(mData)

if __name__ == "__main__":
    main()

    