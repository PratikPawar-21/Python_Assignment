def main():
    no = int(input("Enter number :"))

    for i in range(no):
        for j in range(no-i):
            print( "*",end= " ")
        print()
        
if __name__ == "__main__":
    main()