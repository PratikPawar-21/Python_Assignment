minimum = lambda no1,no2 : no1 if(no1<no2) else no2

def main():
    no1 = int(input("enter no1 : "))
    no2 = int(input("enter no2 : "))

    ans = minimum(no1,no2)
    print("minimum number of given number : ",ans)

if __name__ == "__main__":
    main()