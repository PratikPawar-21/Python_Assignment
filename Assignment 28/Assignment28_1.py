def main():
    try:
        name = input("enter file name :")

        fobj = open(name, "r")

        line = fobj.readlines()
        nooflines = len(line)

        print(f" total number of lines in {name} is {nooflines}")
        fobj.close()

    except FileNotFoundError:
        print(f"{name} does not exist")

if __name__ == "__main__":
    main()