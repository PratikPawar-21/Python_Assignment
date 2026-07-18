def main():

    sum = 0

    no= int(input("Enter number :"))

    while no  > 0:
        digit = no % 10
        sum = sum + digit
        no=no//10
       
    print("number of digit:",sum)


if __name__ == "__main__":
    main()