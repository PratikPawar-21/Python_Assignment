def ChkNum(p):

    if p % 2 == 0:
        return True
    else:
        return False

def main():
    no = int(input("Enter a number :"))

    Ret = ChkNum(no)

    if Ret == True:
        print("number is even ")
    else:
        print("number is odd")

if __name__ == "__main__":
    main()
