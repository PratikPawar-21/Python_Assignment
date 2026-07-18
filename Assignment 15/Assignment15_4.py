from functools import reduce

add = lambda no1,no2 : no1 + no2


def main():
    data = [11,12,13,15,16]

    Ret = reduce(add,data)

    print(Ret)

if __name__ == "__main__":
    main()