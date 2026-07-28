class Circle:
    PI = 3.14

    def __init__(self):
        self.Radius = 0.0
        self.Area = 0.0
        self.Cercumferance = 0.0

    def Accept(self):
        self.Radius = float(input("Enter Radius: "))

        
    def CalculateArea(self):
        self.Area = Circle.PI * self.Radius * self.Radius

        
    def CalculateCercumferance(self):
        self.Cercumferance = 2 * Circle.PI * self.Radius

    def display(self):
        print("Radius :", self.Radius)
        print("Area :", self.Area)
        print("Cercumferance :", self.Cercumferance)

def main():

    no = int(input("Enter number circle object :"))

    obj = []

    for i in range(no):
        print("Circle object :",i + 1)
        c = Circle()

        c.Accept()
        c.CalculateArea()
        c.CalculateCercumferance()
        c.display()
        obj.append(c)

if __name__ == "__main__":
    main()