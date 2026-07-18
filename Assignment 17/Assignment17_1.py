import arithmatic

def main():
    no1 = int(input("Enteer first no : "))
    no2 = int(input("Enter second no : "))

    print("Addition of given no is : ", arithmatic.Add(no1,no2))
    print("Substraction is : ", arithmatic.Sub(no1,no2))
    print("multiplication is : ", arithmatic.Mul(no1,no2))
    print("Division is : ", arithmatic.div(no1,no2))


if __name__ == "__main__":
    main()