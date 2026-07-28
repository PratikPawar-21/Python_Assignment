def main():
    try:
        name = input("enter file name :")

        fobj = open(name,"r")

        line = fobj.read()
        words = line.split()
        nooflines = len(words)

        print(f" total number of words in {name} is {nooflines}")
        fobj.close()

    except FileNotFoundError:
        print(f"{name} does not exist")

if __name__ == "__main__":
    main()