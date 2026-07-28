def main():
    try:
        filename = input("Enter file name : ")
        string = input("Enter string : ")

        fobj = open(filename, "r")

        data = fobj.read()

        count = data.count(string)

        print("Frequency of", string, "is", count)

        fobj.close()

    except FileNotFoundError:
        print("File not found")

if __name__ == "__main__":
    main()