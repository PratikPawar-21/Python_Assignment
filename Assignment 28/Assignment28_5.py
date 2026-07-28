def main():
    try:
        filename = input("Enter file name : ")
        search = input("Enter word to search : ")

        fobj = open(filename, "r")

        data = fobj.read()

        if search in data:
            print("Word found")
        else:
            print("Word not found")

        fobj.close()

    except FileNotFoundError:
        print("File not found")

if __name__ == "__main__":
    main()