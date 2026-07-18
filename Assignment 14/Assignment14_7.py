divisible = lambda no :(no % 5 == 0) 

def main():
    no = int(input("Enter number :"))

    ans = divisible(no)

    if ans == True:
        print("Number is divisible by five ")
    else:
        print("Number is not divisible by five")

if __name__ == "__main__":
    main()