# Program which accepts Marks and display Grade
def DisplayGrade(Marks):
    if Marks >= 75:
        print("Distinction")
    elif  Marks >=60 :
        print("First Class")
    elif Marks >= 50 :
        print("Second class")
    elif Marks <= 50 :
        print("Fail")

def main():
    Marks = float(input("Enter the Marks : "))
    DisplayGrade(Marks)
    
if __name__ == "__main__":
    main()
