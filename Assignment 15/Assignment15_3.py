checkodd = lambda no : (no % 2 != 0)

def main():
    data = [1,2,3,4,5,6]

    ret = list(filter(checkodd,data))
    print(ret)

if __name__ == "__main__":
    main()