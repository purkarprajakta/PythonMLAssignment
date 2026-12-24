#write a program which accept a number and print multiplication table of that number 

def MultiplicationTable(No):
    Result = 0
    ListTable = []
    for i in range(1,11):
        Result = No * i
       # print(Result, end = " ") # we do not print in function so sending this output in list
        ListTable.append(Result)     
    return ListTable  
       
       

def main():
    Value = int(input("Enter number : "))
    ListTable = MultiplicationTable(Value)
    print(ListTable)

if __name__ == "__main__":
    main()