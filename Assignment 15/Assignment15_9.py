from functools import reduce

sum = lambda no1, no2 : no1*no2

def main():
    data = [1,2,3,4,5,6]

    Ret = reduce(sum,data)

    print(Ret)

if __name__ == "__main__":
    main()