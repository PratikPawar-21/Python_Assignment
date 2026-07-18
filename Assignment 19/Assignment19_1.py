power = lambda no1 : no1 ** 2

def main():
    print("Enter any number")
    no1 = int(input())

    ret = power(no1)
    print(ret)

if __name__ == "__main__":
    main()