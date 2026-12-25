#Program to calculate Are of circle
def AreaOfCircle(Radius):
    PI =3.14
    Area = PI * Radius * Radius
    return Area

def main():
    Radius = float(input("Enter Radius of a circle : "))
    Area = AreaOfCircle(Radius)
    print("Area Of circle is ",Area)
if __name__ == "__main__":
    main()