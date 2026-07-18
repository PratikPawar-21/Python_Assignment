def main():

    no = int(input("Enter size of :"))
    list = []

    for i in range(no):
        x = int(input())
        list.append(x)
    print(list)

    num = int(input("enter any number from list"))
    count = 0

    for i in list:
        if i == num:
            count +=1
        print(count)

if __name__ == "__main__":
    main()