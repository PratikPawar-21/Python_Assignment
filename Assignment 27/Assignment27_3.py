class Number:

    def __init__(self, value):
        self.value = value

    def ChkPrime(self):
        if self.value <= 1:
            return False

        for i in range(2, self.value):
            if self.value % i == 0:
                return False

        return True

    def ChkPerfect(self):
        sum = 0

        for i in range(1, self.value):
            if self.value % i == 0:
                sum += i

        return sum == self.value

    def Factors(self):
        print("Factors are :", end=" ")

        for i in range(1, self.value + 1):
            if self.value % i == 0:
                print(i, end=" ")

        print()

    def SumFactors(self):
        sum = 0

        for i in range(1, self.value + 1):
            if self.value % i == 0:
                sum += i

        return sum


def main():

    obj1 = Number(int(input("Enter first number : ")))

    print("\nFor Number :", obj1.value)

    if obj1.ChkPrime():
        print("It is a Prime Number")
    else:
        print("It is not a Prime Number")

    if obj1.ChkPerfect():
        print("It is a Perfect Number")
    else:
        print("It is not a Perfect Number")

    obj1.Factors()
    print("Sum of Factors :", obj1.SumFactors())

    print("\n-------------------------\n")

    obj2 = Number(int(input("Enter second number : ")))

    print("\nFor Number :", obj2.value)

    if obj2.ChkPrime():
        print("It is a Prime Number")
    else:
        print("It is not a Prime Number")

    if obj2.ChkPerfect():
        print("It is a Perfect Number")
    else:
        print("It is not a Perfect Number")

    obj2.Factors()
    print("Sum of Factors :", obj2.SumFactors())


if __name__ == "__main__":
    main()