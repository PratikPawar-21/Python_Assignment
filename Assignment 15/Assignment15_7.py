checkstring = lambda no: len(no) >= 5

def main():
    data = ["ram","sham","swapnil","krushna","dhanajay"]

    Ret = list(filter(checkstring,data))

    print(Ret)

if __name__ == "__main__":
    main()