#lambda function using filter() which will accept list of numbers and returns list of  numbers divisible by 3 and 5
#def filterX(Divisible,Data):


Divisible = lambda x: x % 3 ==0 and x % 5 == 0
print(Divisible)

def main():
    #accept list of nums
    Data = []
    Size =int(input("Enter number of elements : "))
    for i in range(Size):
        No = int(input())
        Data.append(No)
    #print(Data)
    Ans = list(filter(Divisible,Data))
    print(Ans)



if __name__ == "__main__":
    main()