div = lambda no : no % 3 == 0 and no % 5 == 0

def main():
    data = [11,12,13,14,15,16,17,18]

    Ret = list(filter(div,data))

    print(Ret)

if __name__ == "__main__":
    main()