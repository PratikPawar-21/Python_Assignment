Even = lambda no :True if(no % 2 == 0) else False

def main():

    no = int(input("Enter number:"))

    ans = Even(no)

    print(ans)

if __name__ == "__main__":
    main()