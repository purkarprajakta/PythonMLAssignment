#Program which accepts one number and checks whether it is prime or not
#Prime-if the number is divisible by 1 and itself and has 2 factors only

def CheckPrime(No):
    if No <= 1: # 1 has only 1 factor
        return False 
    else:
        for i in range(2,No): #Number is divisible by 1 and itself always so start range is 2 and end is No(exluding)
            if No % i == 0:
                break
                          
        else:
            return True
         
def main():
  Value =  int(input("Enter the number : "))
  Result =  CheckPrime(Value)   
  if Result == True:
      print("Prime Number")

if  __name__ == "__main__":
    main()
