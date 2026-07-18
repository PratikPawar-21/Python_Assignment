from functools import reduce

minimum = lambda no1,no2 : no1 if no1<no2 else no2


def main():
    data = [11,12,13,15,16]

    Ret = reduce(minimum,data)

    print(Ret)

if __name__ == "__main__":
    main()