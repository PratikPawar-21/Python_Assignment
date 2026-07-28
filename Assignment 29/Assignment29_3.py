import sys

def main():
    try:
        source = input("Enter existing file name : ")
        destination = input("Enter new file name : ")

        fobjs = open(source, "r")
        fobjd = open(destination, "w")

        for line in fobjs:
            fobjd.write(line)

        print(f"Contents of {source} copied into {destination}.")

        fobjs.close()
        fobjd.close()

    except FileNotFoundError:
        print(f"File '{source}' does not exist.")

if __name__ == "__main__":
    main()