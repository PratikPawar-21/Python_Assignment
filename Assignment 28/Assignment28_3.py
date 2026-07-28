def main():
    try:
        name = input("Enter file name :")

        fobj = open(name, "r")

        print("\nFile contents are:\n")

        for line in fobj:
            print(line, end="")

        fobj.close()
    
    except FileNotFoundError:
        print(f"File '{name}' does not exist.")


if __name__ == "__main__":
    main()