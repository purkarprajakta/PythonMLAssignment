#Program which accepts length and width of rectangle and prints area

def AreaOfReactangle(length,width):
    Area = length * width
    return Area

def main():
    length = float(input("Enter the length : "))
    width = float(input("Enter the width : "))
    Result = AreaOfReactangle(length,width)
    print(Result)

if __name__ == "__main__":
    main()

