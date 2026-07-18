cube = lambda no :no*no*no

def main():
    n = int(input("Enter first no : "))

    ans = cube(n)
    print("cube of given no is : ",ans)



if __name__ == "__main__":
    main()