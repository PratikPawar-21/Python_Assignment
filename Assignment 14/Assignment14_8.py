addition = lambda no1,no2: no1 + no2

def main():
    no1 =int(input("enter first number :"))
    no2 =int(input("enter second number:"))

    ans=addition(no1,no2)

    print(ans)

if __name__ == "__main__":
    main()