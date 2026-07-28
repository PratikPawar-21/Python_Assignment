def main():
    try:
        name = input("Enter file name :")

        fobj = open(name, "r")

        print("file content are")

        for line in fobj:
            print(line, end=" ")

        fobj.close()

    except FileNotFoundError:
        print("File does not exist")

if __name__ == "__main__":
    main()