def main():
    try:
        name = input("Enter file name :")

        fobj = open(name,"r")

        print("exist in current directory :")

        fobj.close()

    except FileNotFoundError:
        print("Does not exist in current directory ")

if __name__ == "__main__":
    main()