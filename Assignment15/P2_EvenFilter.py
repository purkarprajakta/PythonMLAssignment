#lambda function using filter which accepts list of numbers and return list of even nos
EvenNo = lambda x: x% 2 == 0

def main():
    #Accprt list of nos
    Data =[]
    Size = int(input("Enter the number of elements : "))

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print(Data)

    FData = list(filter(EvenNo,Data))
    print(FData)
   
    

if __name__ == "__main__":
    main()