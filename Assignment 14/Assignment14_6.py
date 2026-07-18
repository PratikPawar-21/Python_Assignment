odd = lambda no :True if no % 2 != 0 else False

def main():
    no = int(input("Enter Number :"))

    ans = odd(no)

    print(ans)

if __name__ == "__main__":
    main()