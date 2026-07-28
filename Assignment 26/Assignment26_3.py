class arithmetic:

    def __init__(self):
        self.value1 = 0
        self.value2 = 0

    def accept(self):
        self.value1 = int(input("enter first number :"))
        self.value2 = int(input("enter second number :"))

    def addition(self):
        return self.value1 + self.value2

    def subtraction(self):
        return self.value1 - self.value2

    def multiplication(self):
        return self.value1 * self.value2

    def division(self):
        if self.value2 == 0:
            return "Division by zero is not possible."
        return self.value1 / self.value2

def main():
    print("----- Object 1 -----")
    obj1 = arithmetic()
    obj1.accept()

    print("addition =", obj1.addition())
    print("subtraction =", obj1.subtraction())
    print("multiplication =", obj1.multiplication())
    print("division =", obj1.division())

    print("\n----- Object 2 -----")
    obj2 = arithmetic()
    obj2.accept()

    print("addition =", obj2.addition())
    print("subtraction =", obj2.subtraction())
    print("multiplication =", obj2.multiplication())
    print("division =", obj2.division())

if __name__ == "__main__":
    main()
