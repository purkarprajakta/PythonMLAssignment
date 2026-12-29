#lambda function using reduce() accepts list of numbers  and returns  product of all elements
from functools import reduce
Product = lambda x,y : x*y

def main():
  Size =  int(input("Enter number of elements : "))
  listOfNum = []
  for i in range(Size):
     No = int(input())
     listOfNum.append(No)
  
  Result =  reduce(Product,listOfNum)
  print(Result)

if __name__ == "__main__":
    main()