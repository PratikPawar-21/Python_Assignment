def main():

    Count = 0

    no= int(input("Enter number :"))

    while no  > 0:
        no=no//10
        Count += 1
       

    print("number of digit:",Count)


if __name__ == "__main__":
    main()