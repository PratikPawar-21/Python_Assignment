maximum = lambda no1,no2 :no1 if(no1>no2) else no2

def main():
    n1 = int(input("Enter first no : "))
    n2 = int(input("Enter second no:"))

    ans = maximum(n1,n2)
    print(" maximum number of given number: ",ans)

if __name__ == "__main__":
    main()